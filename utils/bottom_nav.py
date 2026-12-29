"""Phone bottom bar, like Ola and Uber apps."""
import streamlit as st

from utils.chats import start_new_chat
from utils.style import theme_colors

ITEMS = [
    ("Home", "Home", ":material/home:"),
    ("Ask AI", "Chat", ":material/chat:"),
    ("Code", "Code", ":material/code:"),
    ("My Tests", "Tests", ":material/description:"),
    ("Convert", "Convert", ":material/swap_horiz:"),
    ("Resize", "Resize", ":material/crop:"),
    ("Settings", "Settings", ":material/settings:"),
]


def _go(page: str):
    if page == "Ask AI":
        start_new_chat()
        return
    if page == "Settings":
        st.session_state["editing_avatar"] = False
    st.session_state["page"] = page


def show_bottom_nav():
    c = theme_colors()
    st.markdown(f"""
    <style>
    .st-key-mob_bar, .st-key-bottom_nav {{ display: none !important; }}
    @media (max-width: 768px) {{
        .st-key-bottom_nav {{
            display: flex !important; flex-direction: row !important; flex-wrap: nowrap !important;
            gap: 0 !important; position: fixed; left: 0; right: 0; bottom: 0; z-index: 999990;
            width: 100% !important; padding: 6px 2px calc(6px + env(safe-area-inset-bottom, 0px)) 2px;
            background: {c["BG_CARD"]}F2; border-top: 1px solid {c["BORDER"]};
            border-radius: 18px 18px 0 0; box-shadow: 0 -6px 20px rgba(0,0,0,0.10);
        }}
        .st-key-bottom_nav > div {{ flex: 1 1 0 !important; min-width: 0 !important; width: auto !important; }}
        .stApp main .st-key-bottom_nav button[data-testid^="stBaseButton"] {{
            background-image: none !important; background-color: transparent !important;
            width: 100%; min-height: 50px; padding: 2px 0 !important; border: 0 !important;
            background: transparent !important; box-shadow: none !important; border-radius: 14px !important;
        }}
        .stApp .st-key-bottom_nav button div, .stApp .st-key-bottom_nav button span:has(> [data-testid="stIconMaterial"]) {{
            margin: 0 !important;
        }}
        .stApp .st-key-bottom_nav button > div, .stApp .st-key-bottom_nav button > div > span {{
            display: flex !important; flex-direction: column !important; align-items: center; gap: 2px;
        }}
        .stApp .st-key-bottom_nav button p {{ font-size: 0.62rem !important; white-space: nowrap; }}
        .stApp .st-key-bottom_nav [data-testid="stIconMaterial"] {{ font-size: 1.35rem !important; }}
        .stApp main .st-key-bottom_nav button[data-testid="stBaseButton-primary"][kind] {{ background-color: {c["ACCENT"]}22 !important; }}
        .stApp .st-key-bottom_nav button[data-testid="stBaseButton-primary"] * {{ color: {c["ACCENT"]} !important; }}
        .stApp .block-container {{ padding-bottom: 100px !important; }}
        [data-testid="stBottom"] {{ bottom: 68px !important; }}
    }}
    </style>
    """, unsafe_allow_html=True)

    with st.container(key="bottom_nav"):
        for page, label, icon in ITEMS:
            st.button(label, icon=icon, key=f"bn_{page}", on_click=_go, args=(page,),
                      type="primary" if st.session_state["page"] == page else "secondary")
