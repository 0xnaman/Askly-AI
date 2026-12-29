"""Mind map drawing."""
import base64
import re

import streamlit.components.v1 as components

from utils.safe import clean_svg
from utils.style import theme_colors


def extract_svg(text: str) -> str:
    match = re.search(r"(<svg[\s\S]*</svg>)", text, re.IGNORECASE)
    if not match:
        return ""
    svg = match.group(1)
    if "xmlns=" not in svg:
        svg = svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    return clean_svg(svg)


def render_mindmap_svg(svg_code: str, height: int = 760):
    colors = theme_colors()
    data = base64.b64encode(svg_code.encode("utf-8")).decode()
    # Shown as a picture, so nothing inside the SVG can run.
    components.html(
        f'<div style="background:{colors["BG_CARD"]};border:1px solid {colors["BORDER"]};border-radius:14px;'
        f'padding:12px;box-sizing:border-box;overflow:auto;">'
        f'<img alt="Mind map" src="data:image/svg+xml;base64,{data}" style="width:100%;min-width:900px;"></div>',
        height=height, scrolling=True)
