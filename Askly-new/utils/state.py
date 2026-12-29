"""Values remembered for each visitor, and app language."""
import json

import streamlit as st

from utils.texts import UI_TEXTS

def init_state():
    """Set the starting values once for every visitor."""
    defaults = {
        "page": "Home",
        "theme_mode": "Light",
        "app_lang": "English",
        "answer_lang": "Auto",
        "text_size": "Medium",
        "bot_name": "Askly AI",
        "student_level": "Class 10",
        "ai_engine": "Auto",
        "reply_style": "Moderate",
        "general_q": True,
        "avatar_color": "Green",
        "avatar_face": "Happy",
        "avatar_topper": "Antenna",
        "avatar_custom_img": None,
        "editing_avatar": False,
        "chapter_text": "",
        "chapter_name": "",
        "chapter_img": None,
        "chapter_mime": None,
        "notes_out": "",
        "mindmap_out": "",
        "ask_history": [],
        "chat_sessions": [],
        "active_chat_id": None,
        "editing_idx": None,
        "feedback_map": {},
        "listen_idx": None,
        "details_idx": None,
        "code_out": "",
        "my_tests": [],
        "active_test": None,
        "test_end_ts": None,
        "test_result": None,
        "result_ready_ts": None,
        "test_src_text": "",
        "test_src_name": "",
        "own_qp_bytes": None,
        "own_qp_name": "",
        "own_qp_mime": "",
        "ui_cache": {},
    }
    for k, v in defaults.items():
        st.session_state.setdefault(k, v)

def effective_answer_lang() -> str:
    al = st.session_state.get("answer_lang", "Auto")
    if al == "Auto":
        return st.session_state.get("app_lang", "English")
    return al

def _translate_pack_to_lang(lang: str) -> dict:
    if lang in UI_TEXTS:
        return UI_TEXTS[lang]
    cache = st.session_state.get("ui_cache", {})
    if lang in cache:
        return cache[lang]
    from utils.ai import ask_ai_json  # imported here to avoid a circular import
    try:
        prompt = (
            f"Translate all values in this JSON object naturally into {lang}. "
            f"Keep the JSON keys EXACTLY unchanged. Return ONLY valid JSON.\n\n"
            f"{json.dumps(UI_TEXTS['English'], ensure_ascii=False)}"
        )
        translated = ask_ai_json(prompt)
        cache[lang] = {**UI_TEXTS["English"], **translated}
        st.session_state["ui_cache"] = cache
        return cache[lang]
    except Exception:
        cache[lang] = UI_TEXTS["English"]
        st.session_state["ui_cache"] = cache
        return cache[lang]

def tr(key: str) -> str:
    lang = st.session_state.get("app_lang", "English")
    pack = _translate_pack_to_lang(lang)
    return pack.get(key, UI_TEXTS["English"].get(key, key))

# --- Identity Helper ---
def get_creator_reply() -> str:
    custom = (st.session_state.get("bot_name") or "").strip()
    if custom and custom.lower() not in ("askly ai", "askely ai", "askly", "askely"):
        return f"I am Askly AI ({custom}) made by Naman Tiwari."
    return "I am Askely AI made by Naman Tiwari."
