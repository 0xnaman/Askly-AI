"""Askly AI. Run with: streamlit run app.py"""
import streamlit as st
from PIL import Image

from utils.config import ICON_PATH
from utils.state import init_state, tr
from utils.style import apply_style
from utils.bottom_nav import show_bottom_nav
from utils.nav import show_sidebar
from views import ask_ai, code, convert, home, my_tests, resize, settings


@st.cache_resource
def small_icon():
    """Shrink the big icon once, so every page loads faster."""
    if not ICON_PATH:
        return "🎓"
    image = Image.open(ICON_PATH)
    image.thumbnail((128, 128))
    return image


st.set_page_config(
    page_title="Askly AI",
    page_icon=small_icon(),
    layout="wide",
    initial_sidebar_state="auto",  # closed drawer on phones, open on computers
)

init_state()
apply_style()
show_sidebar()
show_bottom_nav()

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