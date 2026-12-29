"""Askly AI. Run with: streamlit run app.py"""
import streamlit as st
from PIL import Image

from utils.config import ICON_PATH
from utils.state import init_state, tr
from utils.style import apply_style
from utils.nav import show_bottom_bar, show_sidebar
from views import ask_ai, code, convert, home, my_tests, resize, settings

st.set_page_config(
    page_title="Askly AI",
    page_icon=Image.open(ICON_PATH) if ICON_PATH else "🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_state()
apply_style()
show_sidebar()
show_bottom_bar()

PAGES = {
    "Home": home,
    "Ask AI": ask_ai,
    "Code": code,
    "My Tests": my_tests,
    "Convert": convert,
    "Resize": resize,
    "Settings": settings,
}
view = PAGES.get(st.session_state["page"])
if view:
    view.show()

# --- Footer ---
st.markdown(
    f'<div class="askly-foot">{tr("footer")}</div>',
    unsafe_allow_html=True,
)
