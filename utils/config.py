"""Settings that stay the same: models, links, lists and API keys."""
import os
import re

import streamlit as st
from dotenv import load_dotenv

# --- Config & Internal Models (Hidden from UI) ---
GEMINI_MODEL = "gemini-3.5-flash-lite"

GROQ_MODEL = "openai/gpt-oss-120b"

FEEDBACK_URL = "https://forms.gle/q9c78azU7CrDiaW79"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def find_image(*names) -> str:
    """Find an image in the project folder (or assets/images). Spaces and capitals do not matter."""
    def plain(text):
        return re.sub(r"[\s_\-]+", "", text.lower())

    for name in names:
        for folder in (BASE_DIR, os.path.join(BASE_DIR, "assets"), os.path.join(BASE_DIR, "images")):
            if not os.path.isdir(folder):
                continue
            for file in sorted(os.listdir(folder)):
                if plain(file).startswith(plain(name)) and file.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
                    return os.path.join(folder, file)
    return ""


LOGO_PATH = find_image("Wordmark Askly AI", "logo")

ICON_PATH = find_image("Icon Askly AI")

LEVELS = [f"Class {i}" for i in range(1, 13)] + [
    "B.Tech", "BCA", "NEET", "JEE", "Job Preparation", "Degree", "Other"
]

LANGUAGES = [
    "English", "Hindi", "Hinglish", "Afrikaans", "Albanian", "Amharic",
    "Arabic", "Armenian", "Assamese", "Awadhi", "Azerbaijani", "Basque",
    "Belarusian", "Bengali", "Bhojpuri", "Bodo", "Bosnian", "Bulgarian",
    "Burmese", "Catalan", "Cebuano", "Chhattisgarhi", "Chinese (Simplified)", "Chinese (Traditional)",
    "Croatian", "Czech", "Danish", "Dogri", "Dutch", "Estonian",
    "Filipino", "Finnish", "French", "Galician", "Garhwali", "Georgian",
    "German", "Greek", "Gujarati", "Haitian Creole", "Haryanvi", "Hausa",
    "Hebrew", "Hungarian", "Icelandic", "Igbo", "Indonesian", "Irish",
    "Italian", "Japanese", "Javanese", "Kannada", "Kashmiri", "Kazakh",
    "Khmer", "Konkani", "Korean", "Kumaoni", "Kurdish", "Kyrgyz",
    "Lao", "Latin", "Latvian", "Lithuanian", "Luxembourgish", "Macedonian",
    "Maithili", "Malagasy", "Malay", "Malayalam", "Maltese", "Manipuri",
    "Maori", "Marathi", "Marwari", "Mizo", "Mongolian", "Nepali",
    "Norwegian", "Odia", "Oromo", "Pashto", "Persian", "Polish",
    "Portuguese", "Punjabi", "Rajasthani", "Romanian", "Russian", "Samoan",
    "Sanskrit", "Santali", "Serbian", "Shona", "Sindhi", "Sinhala",
    "Slovak", "Slovenian", "Somali", "Spanish", "Sundanese", "Swahili",
    "Swedish", "Tajik", "Tamil", "Tatar", "Telugu", "Thai",
    "Tibetan", "Tigrinya", "Tulu", "Turkish", "Turkmen", "Ukrainian",
    "Urdu", "Uyghur", "Uzbek", "Vietnamese", "Welsh", "Xhosa",
    "Yiddish", "Yoruba", "Zulu",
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
    7: {"label": "7 Marks Question", "words": "200–300 words"},
    10: {"label": "10 Marks Question", "words": "300–450 words"},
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
    "PDF → Images": ["pdf"],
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
