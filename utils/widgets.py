"""Small reusable pieces of screen."""
import base64
import json
import os
from io import BytesIO
from uuid import uuid4

import streamlit as st
import streamlit.components.v1 as components
from PIL import Image

from utils.safe import safe_js
from utils.state import tr
from utils.style import logo_path, theme_colors

# --- Clean Monochrome SVG Copy Button ---
def copy_button_html(text: str, align: str = "left"):
    colors = theme_colors()
    IS_DARK = colors["IS_DARK"]
    safe_json = safe_js(text)
    uid = uuid4().hex[:8]
    icon_color = "#B8ABA0" if IS_DARK else "#5F6368"
    hover_bg = "#2D251F" if IS_DARK else "#F1F3F4"
    html = f"""
    <!DOCTYPE html>
    <html>
    <head><style>html,body{{margin:0;padding:0;overflow:hidden;background:transparent;}}</style></head>
    <body>
    <div style="display:flex;align-items:center;justify-content:center;width:30px;height:28px;margin:0;padding:0;">
      <button id="cp_{uid}" title="Copy" style="
        background:transparent;border:0;cursor:pointer;padding:0;width:28px;height:28px;
        border-radius:6px;display:flex;align-items:center;justify-content:center;
        color:{icon_color};"
        onmouseover="this.style.background='{hover_bg}'"
        onmouseout="this.style.background='transparent'">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect>
          <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path>
        </svg>
      </button>
    </div>
    <script>
      document.getElementById("cp_{uid}").onclick = async () => {{
        const btn = document.getElementById("cp_{uid}");
        try {{
          await navigator.clipboard.writeText({safe_json});
        }} catch (e) {{
          const ta = document.createElement("textarea");
          ta.value = {safe_json};
          document.body.appendChild(ta);
          ta.select();
          document.execCommand("copy");
          document.body.removeChild(ta);
        }}
        const old = btn.innerHTML;
        btn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#16A34A" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>';
        setTimeout(() => btn.innerHTML = old, 1200);
      }};
    </script>
    </body>
    </html>
    """
    components.html(html, height=28, width=30)

def tts_player_html(text: str):
    colors = theme_colors()
    ACCENT = colors["ACCENT"]
    safe_json = safe_js(text)
    html = f"""
    <div style="display:flex;align-items:center;gap:8px;padding:4px 0;font-family:sans-serif;font-size:13px;">
      <button id="play_tts" style="background:{ACCENT};color:#fff;border:0;border-radius:8px;padding:4px 10px;cursor:pointer;">🔊 Play</button>
      <button id="stop_tts" style="background:#E5E7EB;color:#111;border:0;border-radius:8px;padding:4px 10px;cursor:pointer;">⏹ Stop</button>
    </div>
    <script>
      const synth = window.speechSynthesis;
      document.getElementById("play_tts").onclick = () => {{
        synth.cancel();
        const u = new SpeechSynthesisUtterance({safe_json});
        synth.speak(u);
      }};
      document.getElementById("stop_tts").onclick = () => synth.cancel();
    </script>
    """
    components.html(html, height=40)

def live_countdown_html(end_ts: float, label_prefix: str = "⏳ "):
    colors = theme_colors()
    ACCENT = colors["ACCENT"]
    end_ms = int(end_ts * 1000)
    html = f"""
    <div id="askly_timer_box" style="
        background:#FFE3C4;border:1.5px solid {ACCENT};border-radius:12px;
        padding:8px 14px;text-align:center;font-family:system-ui,sans-serif;
        color:#7C2D12;font-weight:800;font-size:1.1rem;letter-spacing:0.5px;">
        {label_prefix}--:--:--
    </div>
    <script>
      const endMs = {end_ms};
      const prefix = {json.dumps(label_prefix)};
      const box = document.getElementById("askly_timer_box");
      function tick() {{
        const diff = Math.max(0, Math.floor((endMs - Date.now()) / 1000));
        const h = String(Math.floor(diff / 3600)).padStart(2, '0');
        const m = String(Math.floor((diff % 3600) / 60)).padStart(2, '0');
        const s = String(diff % 60).padStart(2, '0');
        if (diff <= 0) {{
          box.style.background = "#FEE2E2";
          box.style.borderColor = "#EF4444";
          box.style.color = "#991B1B";
          box.textContent = "⏰ Time Up! (00:00:00)";
        }} else {{
          box.textContent = prefix + h + ":" + m + ":" + s;
        }}
      }}
      tick();
      setInterval(tick, 1000);
    </script>
    """
    components.html(html, height=58)

def loading_html():
    return f"""
<div class="askly-thinking">
    <div class="askly-dot"></div>
    <span class="askly-shimmer">{tr('thinking')}</span>
</div>
"""

@st.cache_data(show_spinner=False)
def _small_logo(path: str, modified: float) -> str:
    """Shrink the logo once and reuse it, so pages load faster."""
    image = Image.open(path).convert("RGBA")
    image.thumbnail((600, 600))
    out = BytesIO()
    image.save(out, format="WEBP", quality=85)
    return base64.b64encode(out.getvalue()).decode()

def show_logo():
    path = logo_path()
    data = _small_logo(path, os.path.getmtime(path))
    # Black panel behind the wordmark, so light letters can be seen on the light theme.
    st.markdown(
        '<div style="background:#000000;border:1.5px solid #E6AC27;border-radius:14px;box-shadow:0 0 10px rgba(230,172,39,0.35);padding:10px 8px;margin:4px 0 12px 0;box-sizing:border-box;'
        'pointer-events:none;user-select:none;">'
        f'<img src="data:image/webp;base64,{data}" alt="Askly AI" draggable="false" '
        'style="display:block;width:100%;pointer-events:none;user-select:none;'
        '-webkit-user-drag:none;-webkit-touch-callout:none;"></div>',
        unsafe_allow_html=True,
    )
