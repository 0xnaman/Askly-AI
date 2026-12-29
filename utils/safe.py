"""Safety helpers: friendly errors, safe text for scripts and SVG, AI usage limit."""
import json
import re
import time
import xml.etree.ElementTree as ET

import streamlit as st

AI_CALLS = 40          # how many AI requests one visitor can make ...
AI_WINDOW = 10 * 60    # ... in this many seconds


class UserError(RuntimeError):
    """An error whose message is safe to show to the student."""


def friendly(error) -> str:
    """Never show internal details (model names, paths) on the website."""
    if isinstance(error, UserError):
        return str(error)
    print(f"[askly error] {type(error).__name__}: {error}", flush=True)  # visible only in server logs
    text = str(error)
    if "429" in text or "RESOURCE_EXHAUSTED" in text or "rate_limit" in text:
        return "AI ki limit abhi khatam ho gayi hai. Thodi der baad try karein."
    return "Kuch gadbad ho gayi. Dobara try karein."


def limit_ai_calls():
    now = time.time()
    calls = [t for t in st.session_state.get("ai_calls", []) if now - t < AI_WINDOW]
    if len(calls) >= AI_CALLS:
        raise UserError("Bahut saari requests ho gayi. Kuch minute baad try karein.")
    st.session_state["ai_calls"] = calls + [now]


def safe_js(text: str) -> str:
    """Text placed inside <script>. Stops '</script>' from breaking out."""
    return json.dumps(text).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def remove_remote_images(text: str) -> str:
    """An image link in an AI answer could send data to another website."""
    return re.sub(r"!\[([^\]]*)\]\(\s*https?:[^)]*\)", r"\1", text)


def clean_svg(svg: str) -> str:
    """Remove scripts and outside links from an AI-made SVG. Returns "" if it is broken."""
    if "<!DOCTYPE" in svg.upper() or "<!ENTITY" in svg.upper():
        return ""
    svg = re.sub(r"&(?!(amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)", "&amp;", svg)
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
    try:
        root = ET.fromstring(svg)
    except ET.ParseError:
        return ""
    banned = {"script", "foreignobject", "iframe", "image", "a", "animate", "set"}

    def local(name):
        return name.rsplit("}", 1)[-1].lower()

    for parent in list(root.iter()):
        for child in list(parent):
            if local(child.tag) in banned:
                parent.remove(child)
    for node in root.iter():
        for key, value in list(node.attrib.items()):
            if local(key).startswith("on") or (local(key) == "href" and not value.startswith("#")):
                del node.attrib[key]
        if local(node.tag) == "style" and node.text and re.search(r"@import|url\(\s*['\"]?(?!#)", node.text):
            node.text = ""
    return ET.tostring(root, encoding="unicode")
