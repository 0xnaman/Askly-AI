"""Talking to Gemini and Groq."""
import json
import re

import streamlit as st
from google import genai
from google.genai import types
from groq import Groq

from utils.config import GEMINI_MODEL, GOOGLE_API_KEY, GROQ_API_KEY, GROQ_MODEL
from utils.files import extract_docx, extract_pdf
from utils.state import get_creator_reply

# --- AI Helpers (Model names never revealed to user) ---
def _identity_instruction() -> str:
    exact = get_creator_reply()
    gen_rule = ""
    if not st.session_state.get("general_q", True):
        gen_rule = (
            "IMPORTANT SCOPE RULE: Only answer academic, study, exam, coding, and educational questions. "
            "If the user asks a casual/non-study general question, politely remind them to turn on 'Answer general questions' in Settings. "
        )
    return (
        f"IMPORTANT IDENTITY RULE: If the user asks who made you, who created you, who built you, "
        f"who developed you, who is your owner/creator, or any question with the same meaning in ANY language "
        f"(e.g. Hindi, Hinglish, English, etc.), you must reply ONLY with this exact sentence and nothing before or after it: "
        f"{exact} "
        f"{gen_rule}"
        f"Never mention Google, Gemini, Groq, Meta, Llama, or any AI model name anywhere in your answers."
    )

def call_gemini(prompt: str, file_bytes: bytes = None, mime_type: str = None, json_mode: bool = False) -> str:
    if not GOOGLE_API_KEY:
        raise RuntimeError("API key missing (.env file check karein)")
    client = genai.Client(api_key=GOOGLE_API_KEY)
    contents = []
    if file_bytes and mime_type:
        contents.append(types.Part.from_bytes(data=file_bytes, mime_type=mime_type))
    contents.append(prompt)
    cfg = {"system_instruction": _identity_instruction()}
    if json_mode:
        cfg["response_mime_type"] = "application/json"
    resp = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=contents,
        config=cfg,
    )
    return resp.text or ""

def call_gemini_multi(prompt: str, files: list) -> str:
    if not GOOGLE_API_KEY:
        raise RuntimeError("API key missing (.env file check karein)")
    client = genai.Client(api_key=GOOGLE_API_KEY)
    contents = []
    extra_text = ""
    for f in files:
        lname = f.name.lower()
        if lname.endswith(".pdf"):
            try:
                txt = extract_pdf(f)
                if txt.strip():
                    extra_text += f"\n\n[FILE: {f.name}]\n{txt[:12000]}"
                else:
                    contents.append(types.Part.from_bytes(data=f.getvalue(), mime_type="application/pdf"))
            except Exception:
                contents.append(types.Part.from_bytes(data=f.getvalue(), mime_type="application/pdf"))
        elif f.type and f.type.startswith("image/"):
            contents.append(types.Part.from_bytes(data=f.getvalue(), mime_type=f.type))
        elif lname.endswith(".docx"):
            extra_text += f"\n\n[FILE: {f.name}]\n{extract_docx(f)[:12000]}"
    contents.append(prompt + extra_text)
    resp = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=contents,
        config={"system_instruction": _identity_instruction()},
    )
    return resp.text or ""

def call_groq(prompt: str, json_mode: bool = False) -> str:
    if not GROQ_API_KEY:
        raise RuntimeError("API key missing (.env file check karein)")
    client = Groq(api_key=GROQ_API_KEY)
    kwargs = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": _identity_instruction()},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.4,
    }
    if json_mode:
        kwargs["response_format"] = {"type": "json_object"}
    resp = client.chat.completions.create(**kwargs)
    return resp.choices[0].message.content or ""

def ask_ai(prompt: str, file_bytes: bytes = None, mime_type: str = None) -> str:
    engine = st.session_state["ai_engine"]
    if file_bytes and mime_type:
        return call_gemini(prompt, file_bytes, mime_type)
    if engine == "Fast Mode":
        return call_groq(prompt)
    if engine == "Standard Mode":
        return call_gemini(prompt)
    try:
        return call_groq(prompt)
    except Exception:
        return call_gemini(prompt)

def ask_ai_json(prompt: str) -> dict:
    last_err = None
    for fn in (lambda: call_gemini(prompt, json_mode=True), lambda: call_groq(prompt, json_mode=True)):
        try:
            raw = fn()
            return parse_json_block(raw)
        except Exception as e:
            last_err = e
    raise ValueError(f"Invalid JSON response from AI: {last_err}")

def parse_json_block(text: str) -> dict:
    cleaned = text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("JSON object not found")
    snippet = cleaned[start:end + 1]
    snippet = re.sub(r",\s*([}\]])", r"\1", snippet)
    return json.loads(snippet)
