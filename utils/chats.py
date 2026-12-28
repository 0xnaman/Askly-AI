"""Chat history."""
from uuid import uuid4

import streamlit as st

# --- Chat Session Helpers ---
def save_current_chat():
    history = st.session_state.get("ask_history", [])
    if not history:
        return
    cid = st.session_state.get("active_chat_id")
    first_user = next((m["content"] for m in history if m["role"] == "user"), "New chat")
    title = first_user.replace("\n", " ").strip()[:28]
    if cid:
        for s in st.session_state["chat_sessions"]:
            if s["id"] == cid:
                s["messages"] = list(history)
                s["title"] = title
                return
    new_id = uuid4().hex[:8]
    st.session_state["active_chat_id"] = new_id
    st.session_state["chat_sessions"].insert(0, {
        "id": new_id,
        "title": title,
        "messages": list(history),
    })

def start_new_chat():
    save_current_chat()
    st.session_state["ask_history"] = []
    st.session_state["active_chat_id"] = None
    st.session_state["editing_idx"] = None
    st.session_state["listen_idx"] = None
    st.session_state["details_idx"] = None
    st.session_state["page"] = "Ask AI"

def branch_chat_at(idx: int):
    subset = [dict(m) for m in st.session_state["ask_history"][:idx + 1]]
    first_user = next((m["content"] for m in subset if m["role"] == "user"), "Branched chat")
    new_id = uuid4().hex[:8]
    st.session_state["chat_sessions"].insert(0, {
        "id": new_id,
        "title": "⎇ " + first_user.replace("\n", " ").strip()[:24],
        "messages": subset,
    })
    st.session_state["active_chat_id"] = new_id
    st.session_state["ask_history"] = subset
    st.session_state["editing_idx"] = None
    st.session_state["listen_idx"] = None
    st.session_state["details_idx"] = None

def load_chat(cid: str):
    save_current_chat()
    for s in st.session_state["chat_sessions"]:
        if s["id"] == cid:
            st.session_state["active_chat_id"] = cid
            st.session_state["ask_history"] = list(s["messages"])
            st.session_state["editing_idx"] = None
            st.session_state["page"] = "Ask AI"
            return

def delete_chat(cid: str):
    st.session_state["chat_sessions"] = [s for s in st.session_state["chat_sessions"] if s["id"] != cid]
    if st.session_state.get("active_chat_id") == cid:
        st.session_state["active_chat_id"] = None
        st.session_state["ask_history"] = []
