"""Settings that stay the same: models, links, lists and API keys."""
import os

import streamlit as st
from dotenv import load_dotenv

# --- Config & Internal Models (Hidden from UI) ---
GEMINI_MODEL = "gemini-3.5-flash-lite"

GROQ_MODEL = "openai/gpt-oss-120b"

FEEDBACK_URL = "https://forms.gle/q9c78azU7CrDiaW79"

def get_logo_path() -> str:
    """Checks common filenames so the logo loads automatically."""
    candidates = [
        "Wordmark Askly AI.png",
        "logo.png",
        "logo.webp",
        "logo.jpg",
        "e358536b-7eeb-472d-975a-e6f715f62b38_2.png",
        "e358536b-7eeb-472d-975a-e6f715f62b38.png",
    ]
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for name in candidates:
        p1 = os.path.join(base_dir, name)
        if os.path.exists(p1):
            return p1
        if os.path.exists(name):
            return name
    return ""

LOGO_PATH = get_logo_path()

LEVELS = [f"Class {i}" for i in range(1, 13)] + [
    "B.Tech", "NEET", "JEE", "Job Preparation", "Degree", "Other"
]

LANGUAGES = [
    "English", "Hindi", "Hinglish", "Bengali", "Tamil", "Telugu",
    "Marathi", "Kannada", "Urdu", "Spanish", "French", "German", "Japanese"
]

ANSWER_LANGUAGES = ["Auto"] + LANGUAGES

NAV_ITEMS = ["Code", "My Tests", "Convert", "Resize"]

NAV_ICONS = {
    "Home": "🏠",
    "Ask AI": "💬",
    "Code": "💻",
    "My Tests": "📝",
    "Convert": "🔄",
    "Resize": "📐",
}

# --- Exam Word Limit & Marking Database ---
EXAM_MARKING_DB = {
    1: {"label": "MCQ (1 mark each)", "words": "Single option"},
    2: {"label": "2 Marks Question", "words": "20–40 words"},
    3: {"label": "3 Marks Question", "words": "50–80 words"},
    4: {"label": "4 Marks Question", "words": "80–120 words"},
    5: {"label": "5 Marks Question", "words": "120–180 words (about half to one page)"},
}

BOT_COLORS = {
    "Green": "#0B7A4B",
    "Blue": "#2563EB",
    "Purple": "#7C3AED",
    "Pink": "#BE185D",
    "Orange": "#C2410C",
    "Dark": "#334155",
}

TEXT_SIZE_MAP = {
    "Small": ("0.92rem", "0.94rem"),
    "Medium": ("1rem", "1.05rem"),
    "Large": ("1.12rem", "1.18rem"),
}

CONVERT_TOOLS = {
    "PDF → Word": ["pdf"],
    "Word → PDF": ["docx"],
    "Images → PDF": ["png", "jpg", "jpeg"],
    "Merge PDF": ["pdf"],
    "Split PDF": ["pdf"],
    "Compress PDF": ["pdf"],
    "Image → PNG": ["png", "jpg", "jpeg", "webp"],
    "Image → JPEG": ["png", "jpg", "jpeg", "webp"],
    "Image → WEBP": ["png", "jpg", "jpeg", "webp"],
}

RESIZE_PRESETS = {
    "Custom": None,
    "Passport Photo (200×230 px, ≤50 KB)": (200, 230, 50),
    "Exam Signature (140×60 px, ≤20 KB)": (140, 60, 20),
    "Passport Square (300×300 px, ≤100 KB)": (300, 300, 100),
    "Postcard Photo (400×600 px, ≤200 KB)": (400, 600, 200),
}

load_dotenv()


def get_key(name: str) -> str:
    val = os.getenv(name)
    if val:
        return val
    try:
        return st.secrets.get(name, "") or ""
    except Exception:
        return ""

GOOGLE_API_KEY = get_key("GOOGLE_API_KEY")

GROQ_API_KEY = get_key("GROQ_API_KEY")
