"""Mind map drawing."""
import re

import streamlit.components.v1 as components

from utils.style import theme_colors

# --- Visual Mind Map Helpers ---
def extract_svg(text: str) -> str:
    match = re.search(r"(<svg[\s\S]*?</svg>)", text, re.IGNORECASE)
    if not match:
        return ""
    svg = match.group(1)
    if "xmlns=" not in svg:
        svg = svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    return svg

def render_mindmap_svg(svg_code: str, height: int = 760):
    colors = theme_colors()
    BG_CARD = colors["BG_CARD"]
    BORDER = colors["BORDER"]
    html = f"""
    <div style="
        background:{BG_CARD};
        border:1px solid {BORDER};
        border-radius:14px;
        padding:12px;
        width:100%;
        box-sizing:border-box;
        overflow:auto;
    ">
        <div style="min-width: 900px;">
            {svg_code}
        </div>
    </div>
    """
    components.html(html, height=height, scrolling=True)
