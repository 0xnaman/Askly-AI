"""Sidebar and phone bottom bar."""
import streamlit as st

from utils.chats import delete_chat, load_chat, start_new_chat
from utils.config import FEEDBACK_URL, GOOGLE_API_KEY, GROQ_API_KEY, NAV_ICONS, NAV_ITEMS
from utils.state import tr
from utils.style import logo_path
from utils.widgets import show_logo

def go(page: str):
    """Runs before the page is drawn, so one click means one run."""
    if page == "Settings":
        st.session_state["editing_avatar"] = False
    st.session_state["page"] = page

def show_sidebar():
    """Left sidebar on computers."""
    with st.sidebar:
        if logo_path():
            with st.container(key="sb_logo_box"):
                show_logo()
        else:
            st.markdown('<div class="sb-brand">🎓 <span>Askly AI</span></div>', unsafe_allow_html=True)

        if not (GOOGLE_API_KEY or GROQ_API_KEY):
            st.error("API keys missing (.env check karein)")

        is_home = st.session_state["page"] == "Home"
        st.button(
            f"🏠  {tr('nav_Home')}",
            on_click=go, args=("Home",),
            key="side_Home",
            use_container_width=True,
            type="primary" if is_home else "secondary",
        )

        is_ask = st.session_state["page"] == "Ask AI"
        st.button(
            f"💬  {tr('new_chat_ask')}",
            on_click=start_new_chat,
            key="new_chat_ask_btn",
            use_container_width=True,
            type="primary" if is_ask else "secondary",
        )

        for item in NAV_ITEMS:
            is_active = st.session_state["page"] == item
            st.button(
                f"{NAV_ICONS[item]}  {tr('nav_' + item)}",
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
                f"⚙️  {tr('nav_Settings')}",
                on_click=go, args=("Settings",),
                key="side_Settings",
                use_container_width=True,
                type="primary" if st.session_state["page"] == "Settings" else "secondary",
            )
            st.link_button(f"💬  {tr('feedback')}", FEEDBACK_URL, use_container_width=True)

def show_bottom_bar():
    """Bottom bar on phones."""
    with st.container(key="mob_bar"):
        mob_items = ["Home", "Ask AI"] + NAV_ITEMS + ["Settings"]
        mob_icons = {**NAV_ICONS, "Settings": "⚙️"}
        mcols = st.columns(len(mob_items))
        for i, item in enumerate(mob_items):
            with mcols[i]:
                st.button(
                    mob_icons[item],
                    on_click=start_new_chat if item == "Ask AI" else go,
                    args=() if item == "Ask AI" else (item,),
                    key=f"mob_{item}",
                    help=tr("nav_" + item),
                    use_container_width=True,
                    type="primary" if st.session_state["page"] == item else "secondary",
                )
