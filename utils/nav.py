"""Sidebar."""
import streamlit as st

from utils.chats import delete_chat, load_chat, start_new_chat
from utils.config import FEEDBACK_URL, GOOGLE_API_KEY, GROQ_API_KEY, NAV_ITEMS
from utils.state import tr
from utils.style import logo_path
from utils.widgets import show_logo

# Clean line icons for the menu (look the same on every device).
MENU_ICONS = {
    "Code": ":material/code:",
    "My Tests": ":material/quiz:",
    "Convert": ":material/sync_alt:",
    "Resize": ":material/aspect_ratio:",
}

def go(page: str):
    """Runs before the page is drawn, so one click means one run."""
    if page == "Settings":
        st.session_state["editing_avatar"] = False
    st.session_state["page"] = page

def show_sidebar():
    """Left sidebar."""
    with st.sidebar:
        if logo_path():
            with st.container(key="sb_logo_box"):
                show_logo()
        else:
            st.markdown('<div class="sb-brand">🎓 <span>Askly AI</span></div>', unsafe_allow_html=True)

        if not (GOOGLE_API_KEY or GROQ_API_KEY):
            st.error("API keys missing (.env check karein)")

        st.button(
            tr("new_chat_ask"),
            icon=":material/edit_square:",
            on_click=start_new_chat,
            key="new_chat_ask_btn",
            use_container_width=True,
        )

        is_home = st.session_state["page"] == "Home"
        st.button(
            tr("nav_Home"),
            icon=":material/home:",
            on_click=go, args=("Home",),
            key="side_Home",
            use_container_width=True,
            type="primary" if is_home else "secondary",
        )

        for item in NAV_ITEMS:
            is_active = st.session_state["page"] == item
            st.button(
                tr("nav_" + item),
                icon=MENU_ICONS.get(item),
                on_click=go, args=(item,),
                key=f"side_{item}",
                use_container_width=True,
                type="primary" if is_active else "secondary",
            )

        st.markdown(f'<div class="sb-section-label">{tr("recent")}</div>', unsafe_allow_html=True)
        with st.container(key="history_box"):
            if not st.session_state["chat_sessions"]:
                st.caption(tr("no_recent"))
            else:
                for s in st.session_state["chat_sessions"][:15]:
                    is_current = st.session_state.get("active_chat_id") == s["id"] and st.session_state["page"] == "Ask AI"
                    hc1, hc2 = st.columns([6, 1])
                    hc1.button(
                        s["title"],
                        on_click=load_chat, args=(s["id"],),
                        key=f"load_chat_{s['id']}",
                        use_container_width=True,
                        type="primary" if is_current else "secondary",
                    )
                    hc2.button("×", key=f"del_chat_{s['id']}", help="Delete chat",
                               on_click=delete_chat, args=(s["id"],))

        with st.container(key="sidebar_bottom"):
            st.button(
                tr("nav_Settings"),
                icon=":material/settings:",
                on_click=go, args=("Settings",),
                key="side_Settings",
                use_container_width=True,
                type="primary" if st.session_state["page"] == "Settings" else "secondary",
            )
            st.link_button(tr("feedback"), FEEDBACK_URL, icon=":material/chat_bubble:", use_container_width=True)
