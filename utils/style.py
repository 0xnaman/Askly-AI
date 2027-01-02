"""Colours and CSS."""

import streamlit as st

from utils.config import LOGO_PATH, TEXT_SIZE_MAP

def theme_colors():
    """Colours for the chosen theme."""
    IS_DARK = st.session_state.get("theme_mode") == "Dark"
    if IS_DARK:
        # Neutral charcoal-grey palette; purple accent.
        BG_APP = "#202124"
        BG_SIDEBAR = "#252629"
        BG_CARD = "#292A2D"
        BORDER = "#3C4043"
        TEXT_MAIN = "#F1F3F4"
        TEXT_MUTED = "#B0B5BA"
        HOVER_BG = "#34363A"
        ACTIVE_BG = "#33265E"
        ACTIVE_FG = "#D6CBFF"
        USER_BUBBLE_BG = "#33265E"
        USER_BUBBLE_FG = "#F1EDFF"
        USER_BUBBLE_BD = "#6B55B8"
        BOT_BUBBLE_BG = "#292A2D"
        BOT_BUBBLE_FG = "#F1F3F4"
        CALLOUT_BG = "#303236"
        CALLOUT_BD = "#4A4D52"
        UPLOAD_BG = "#2D2F33"
        UPLOAD_BD = "#8B6CF0"
        SEC_BTN_BG = "#303236"
        SEC_BTN_FG = "#F1F3F4"
        INPUT_BG = "#34363A"
        ACCENT = "#6D3BF5"
        ACCENT_HOVER = "#5B21D6"
    else:
        BG_APP = "#F7F5FF"
        BG_SIDEBAR = "#FBFAFF"
        BG_CARD = "#FFFFFF"
        BORDER = "#E4DEFA"
        TEXT_MAIN = "#17104A"
        TEXT_MUTED = "#655CA3"
        HOVER_BG = "#EEE9FF"
        ACTIVE_BG = "#E3DAFF"
        ACTIVE_FG = "#17104A"
        USER_BUBBLE_BG = "#EBE5FF"
        USER_BUBBLE_FG = "#2E1065"
        USER_BUBBLE_BD = "#B4A3F8"
        BOT_BUBBLE_BG = "#FFFFFF"
        BOT_BUBBLE_FG = "#17104A"
        CALLOUT_BG = "#F0ECFF"
        CALLOUT_BD = "#D9CFFC"
        UPLOAD_BG = "#FAF8FF"
        UPLOAD_BD = "#B4A3F8"
        SEC_BTN_BG = "#FFFFFF"
        SEC_BTN_FG = "#17104A"
        INPUT_BG = "#FFFFFF"
        ACCENT = "#6D3BF5"
        ACCENT_HOVER = "#5B21D6"
    return {
        "BG_APP": BG_APP,
        "BG_SIDEBAR": BG_SIDEBAR,
        "BG_CARD": BG_CARD,
        "BORDER": BORDER,
        "TEXT_MAIN": TEXT_MAIN,
        "TEXT_MUTED": TEXT_MUTED,
        "HOVER_BG": HOVER_BG,
        "ACTIVE_BG": ACTIVE_BG,
        "ACTIVE_FG": ACTIVE_FG,
        "USER_BUBBLE_BG": USER_BUBBLE_BG,
        "USER_BUBBLE_FG": USER_BUBBLE_FG,
        "USER_BUBBLE_BD": USER_BUBBLE_BD,
        "BOT_BUBBLE_BG": BOT_BUBBLE_BG,
        "BOT_BUBBLE_FG": BOT_BUBBLE_FG,
        "CALLOUT_BG": CALLOUT_BG,
        "CALLOUT_BD": CALLOUT_BD,
        "UPLOAD_BG": UPLOAD_BG,
        "UPLOAD_BD": UPLOAD_BD,
        "SEC_BTN_BG": SEC_BTN_BG,
        "SEC_BTN_FG": SEC_BTN_FG,
        "INPUT_BG": INPUT_BG,
        "ACCENT": ACCENT,
        "ACCENT_HOVER": ACCENT_HOVER,
        "IS_DARK": IS_DARK,
        "ERR_BG": "#4A2327" if IS_DARK else "#FFE9EB",
        "WARN_BG": "#453A1C" if IS_DARK else "#FFF6DB",
        "OK_BG": "#1E3D2B" if IS_DARK else "#E6F7EC",
        "INFO_BG": "#1F3350" if IS_DARK else "#E8F1FF",
    }

def logo_path():
    return LOGO_PATH

def apply_style():
    """All the CSS of the website."""
    BODY_SIZE, BUBBLE_SIZE = TEXT_SIZE_MAP.get(st.session_state.get("text_size", "Medium"), ("1rem", "1.05rem"))
    colors = theme_colors()
    BG_APP = colors["BG_APP"]
    BG_SIDEBAR = colors["BG_SIDEBAR"]
    BG_CARD = colors["BG_CARD"]
    BORDER = colors["BORDER"]
    TEXT_MAIN = colors["TEXT_MAIN"]
    TEXT_MUTED = colors["TEXT_MUTED"]
    HOVER_BG = colors["HOVER_BG"]
    ACTIVE_BG = colors["ACTIVE_BG"]
    ACTIVE_FG = colors["ACTIVE_FG"]
    USER_BUBBLE_BG = colors["USER_BUBBLE_BG"]
    USER_BUBBLE_FG = colors["USER_BUBBLE_FG"]
    USER_BUBBLE_BD = colors["USER_BUBBLE_BD"]
    BOT_BUBBLE_BG = colors["BOT_BUBBLE_BG"]
    BOT_BUBBLE_FG = colors["BOT_BUBBLE_FG"]
    CALLOUT_BG = colors["CALLOUT_BG"]
    CALLOUT_BD = colors["CALLOUT_BD"]
    UPLOAD_BG = colors["UPLOAD_BG"]
    UPLOAD_BD = colors["UPLOAD_BD"]
    SEC_BTN_BG = colors["SEC_BTN_BG"]
    SEC_BTN_FG = colors["SEC_BTN_FG"]
    INPUT_BG = colors["INPUT_BG"]
    ACCENT = colors["ACCENT"]
    ACCENT_HOVER = colors["ACCENT_HOVER"]
    ERR_BG, WARN_BG = colors["ERR_BG"], colors["WARN_BG"]
    OK_BG, INFO_BG = colors["OK_BG"], colors["INFO_BG"]
    st.markdown(f"""
    <style>
        [data-testid="stToolbarActions"], [data-testid="stMainMenu"],
        [data-testid="stAppDeployButton"], footer {{ display: none !important; }}

        .stApp, [data-testid="stHeader"] {{
            background-color: {BG_APP} !important;
            color: {TEXT_MAIN} !important;
            font-size: {BODY_SIZE} !important;
        }}
        .stApp p, .stApp label, .stApp h1, .stApp h2, .stApp h3, .stApp h4,
        [data-testid="stMarkdownContainer"] {{
            color: {TEXT_MAIN};
        }}
        .stApp p, .stApp label {{
            font-size: {BODY_SIZE};
        }}
        .block-container {{
            max-width: 1080px !important;
            padding-top: 1.5rem !important;
        }}

        [data-testid="stVerticalBlockBorderWrapper"] {{
            background-color: {BG_CARD} !important;
            border-color: {BORDER} !important;
            border-radius: 16px !important;
        }}

        /* Text boxes, dropdowns and number boxes follow the theme */
        [data-testid="stTextInputRootElement"],
        [data-testid="stTextAreaRootElement"],
        [data-testid="stNumberInputContainer"],
        [data-testid="stSelectbox"] .react-aria-ComboBox > div {{
            background-color: {INPUT_BG} !important;
            border: 1px solid {BORDER} !important;
        }}
        [data-testid="stTextInputRootElement"]:focus-within,
        [data-testid="stTextAreaRootElement"]:focus-within,
        [data-testid="stNumberInputContainer"]:focus-within,
        [data-testid="stSelectbox"] .react-aria-ComboBox > div:focus-within {{
            border-color: {ACCENT} !important;
        }}
        .stApp input, .stApp textarea {{
            background-color: transparent !important;
            color: {TEXT_MAIN} !important;
            -webkit-text-fill-color: {TEXT_MAIN};
            caret-color: {TEXT_MAIN};
        }}
        .stApp input::placeholder, .stApp textarea::placeholder {{
            color: {TEXT_MUTED} !important;
            -webkit-text-fill-color: {TEXT_MUTED};
        }}
        [data-testid="stSelectbox"] button svg,
        [data-testid="stNumberInputContainer"] button {{ color: {TEXT_MAIN} !important; }}

        /* Drop-down lists, pop-up boxes and help tips */
        [data-testid="stSelectboxVirtualDropdown"],
        [data-testid="stPopoverBody"],
        div:has(> [role="listbox"]),
        [role="listbox"] {{
            background-color: {BG_CARD} !important;
            color: {TEXT_MAIN} !important;
        }}
        [role="option"], [role="option"] * {{ color: {TEXT_MAIN} !important; }}
        [role="option"][data-focused], [role="option"][aria-selected="true"],
        [role="option"]:hover {{ background-color: {HOVER_BG} !important; }}
        [data-testid="stTooltipContent"] {{ background-color: {BG_CARD} !important; color: {TEXT_MAIN} !important; }}

        /* Small grey text, expanders and uploaded file names */
        [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {{ color: {TEXT_MUTED} !important; }}
        [data-testid="stFileUploaderDropzoneInstructions"],
        [data-testid="stFileUploaderDropzoneInstructions"] * {{ color: {TEXT_MUTED} !important; }}
        [data-testid="stFileUploaderFile"] *, [data-testid="stFileChip"] * {{ color: {TEXT_MAIN} !important; }}
        [data-testid="stExpander"] summary, [data-testid="stExpander"] summary * {{
            color: {TEXT_MAIN} !important; background-color: transparent !important;
        }}

        /* Error / warning / success boxes stay readable on both themes */
        [data-testid="stAlertContainer"] {{ border: 1px solid {BORDER}; }}
        [data-testid="stAlertContainer"] * {{ color: {TEXT_MAIN} !important; }}
        [data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"]) {{ background-color: {ERR_BG} !important; }}
        [data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]) {{ background-color: {WARN_BG} !important; }}
        [data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]) {{ background-color: {OK_BG} !important; }}
        [data-testid="stAlertContainer"]:has([data-testid="stAlertContentInfo"]) {{ background-color: {INFO_BG} !important; }}

        /* The bar behind the chat box must match the page */
        [data-testid="stBottom"] > div {{ background-color: {BG_APP} !important; }}
        [data-testid="stChatInput"] button:not([data-testid="stChatInputSubmitButton"]),
        [data-testid="stChatInput"] button:not([data-testid="stChatInputSubmitButton"]) * {{
            color: {TEXT_MUTED} !important;
        }}

        /* "+" and "..." pop-up buttons */
        .stApp button[data-testid="stPopoverButton"] {{
            background-color: {SEC_BTN_BG} !important;
            color: {TEXT_MAIN} !important;
            border-color: {BORDER} !important;
        }}

        /* Code blocks in replies */
        [data-testid="stCode"] pre, [data-testid="stMarkdownContainer"] pre {{
            background-color: {CALLOUT_BG} !important;
        }}
        [data-testid="stMarkdownContainer"] :not(pre) > code {{
            background-color: {CALLOUT_BG} !important; color: {TEXT_MAIN} !important;
        }}

        section[data-testid="stSidebar"] {{
            background-color: {BG_SIDEBAR} !important;
            border-right: 1px solid {BORDER} !important;
        }}
        [data-testid="stSidebarHeader"] {{
            height: 2.2rem !important;
            min-height: 2.2rem !important;
            padding: 0.2rem 0.5rem 0 0.5rem !important;
            margin: 0 !important;
        }}
        [data-testid="stSidebarContent"] {{
            display: flex !important;
            flex-direction: column !important;
            height: 100vh !important;
            padding-top: 0 !important;
        }}
        [data-testid="stSidebarUserContent"] {{
            flex: 1 !important;
            display: flex !important;
            flex-direction: column !important;
            padding: 0.1rem 0.75rem 0.75rem 0.75rem !important;
            height: 100% !important;
        }}
        [data-testid="stSidebarUserContent"] > div,
        [data-testid="stSidebarUserContent"] > div > [data-testid="stVerticalBlock"] {{
            flex: 1 !important;
            display: flex !important;
            flex-direction: column !important;
            gap: 3px !important;
            align-items: flex-start !important;
            width: 100% !important;
        }}

        /* Sidebar Logo Wordmark Container (Locked / Non-interactive) */
        .st-key-sb_logo_box {{
            background: transparent !important;
            border-radius: 12px;
            padding: 0 !important;
            margin: -6px 0 10px 0;
            width: 100%;
            pointer-events: none !important;
            user-select: none !important;
        }}
        .st-key-sb_logo_box img {{
            border-radius: 6px;
            pointer-events: none !important;
            user-select: none !important;
            -webkit-user-drag: none !important;
        }}
        .st-key-sb_logo_box button,
        .st-key-sb_logo_box [data-testid="stImageToolbar"],
        .st-key-sb_logo_box [data-testid="StyledFullScreenButton"] {{
            display: none !important;
        }}

        /* Home Hero Logo Container (Locked / Non-interactive) */
        .st-key-hero_logo_box {{
            background: transparent !important;
            border-radius: 16px;
            padding: 0 !important;
            margin: 0 0 12px 0;
            display: inline-block;
            max-width: 340px;
            pointer-events: none !important;
            user-select: none !important;
        }}
        .st-key-hero_logo_box img {{
            border-radius: 8px;
            pointer-events: none !important;
            user-select: none !important;
            -webkit-user-drag: none !important;
        }}
        .st-key-hero_logo_box button,
        .st-key-hero_logo_box [data-testid="stImageToolbar"],
        .st-key-hero_logo_box [data-testid="StyledFullScreenButton"] {{
            display: none !important;
        }}

        .sb-brand {{
            font-size: 1.55rem;
            font-weight: 800;
            color: {TEXT_MAIN};
            padding: 0 10px 10px 10px;
            margin-top: -10px;
            letter-spacing: -0.3px;
            display: flex;
            align-items: center;
            gap: 8px;
            width: 100%;
        }}

        section[data-testid="stSidebar"] .stButton,
        section[data-testid="stSidebar"] .stButton > div,
        section[data-testid="stSidebar"] .stLinkButton,
        section[data-testid="stSidebar"] .stLinkButton > div,
        .st-key-sidebar_bottom .stButton,
        .st-key-sidebar_bottom .stLinkButton {{
            width: 100% !important;
            display: flex !important;
            justify-content: flex-start !important;
            background: transparent !important;
            border: none !important;
            box-shadow: none !important;
        }}
        section[data-testid="stSidebar"] button[data-testid^="stBaseButton-"],
        .st-key-sidebar_bottom button[data-testid^="stBaseButton-"] {{
            width: 100% !important;
            border: none !important;
            background: transparent !important;
            color: {TEXT_MAIN} !important;
            box-shadow: none !important;
            border-radius: 12px !important;
            padding: 8px 14px !important;
            min-height: 40px !important;
            height: auto !important;
            font-weight: 500 !important;
            font-size: 1rem !important;
            display: flex !important;
            justify-content: flex-start !important;
            align-items: center !important;
            text-align: left !important;
        }}
        section[data-testid="stSidebar"] button[data-testid^="stBaseButton-"] > div,
        section[data-testid="stSidebar"] button[data-testid^="stBaseButton-"] p,
        section[data-testid="stSidebar"] button[data-testid^="stBaseButton-"] span {{
            justify-content: flex-start !important;
            text-align: left !important;
            font-size: 1rem !important;
            margin: 0 !important;
            width: auto !important;
            color: inherit !important;
        }}
        section[data-testid="stSidebar"] button[data-testid^="stBaseButton-"]:hover {{
            background-color: {HOVER_BG} !important;
            color: {TEXT_MAIN} !important;
        }}
        section[data-testid="stSidebar"] button[data-testid="stBaseButton-primary"] {{
            background-color: {ACTIVE_BG} !important;
            color: {ACTIVE_FG} !important;
            font-weight: 700 !important;
        }}
        section[data-testid="stSidebar"] .stLinkButton > a,
        .st-key-sidebar_bottom .stLinkButton > a {{
            width: 100% !important;
            border: none !important;
            background: transparent !important;
            color: {TEXT_MAIN} !important;
            box-shadow: none !important;
            border-radius: 12px !important;
            padding: 8px 14px !important;
            min-height: 40px !important;
            display: flex !important;
            justify-content: flex-start !important;
            align-items: center !important;
            text-align: left !important;
            font-size: 1rem !important;
            font-weight: 500 !important;
            text-decoration: none !important;
        }}
        section[data-testid="stSidebar"] .stLinkButton > a > div,
        section[data-testid="stSidebar"] .stLinkButton > a p,
        section[data-testid="stSidebar"] .stLinkButton > a span {{
            justify-content: flex-start !important;
            text-align: left !important;
            margin: 0 !important;
            color: inherit !important;
        }}
        section[data-testid="stSidebar"] .stLinkButton > a:hover {{
            background-color: {HOVER_BG} !important;
            color: {TEXT_MAIN} !important;
        }}

        .sb-section-label {{
            display: block;
            font-size: 0.9rem;
            font-weight: 700;
            color: {TEXT_MAIN};
            padding: 16px 14px 8px 14px;
            margin: 4px 0 4px 0;
            line-height: 1.4;
            width: 100%;
            text-align: left;
        }}
        .st-key-history_box {{
            border: none !important;
            padding: 0 !important;
            margin: 0 !important;
            width: 100% !important;
        }}
        .st-key-history_box [data-testid="stVerticalBlock"] {{
            gap: 4px !important;
            align-items: flex-start !important;
        }}
        .st-key-history_box [data-testid="stHorizontalBlock"] {{
            width: 100% !important;
            align-items: center !important;
            gap: 4px !important;
        }}
        .st-key-history_box button[data-testid^="stBaseButton-"] {{
            font-size: 0.94rem !important;
            color: {TEXT_MUTED} !important;
            padding: 6px 12px !important;
            min-height: 36px !important;
            font-weight: 400 !important;
        }}
        .st-key-history_box [data-testid="stCaptionContainer"] {{
            padding: 2px 14px !important;
            font-size: 0.92rem !important;
            color: {TEXT_MUTED} !important;
        }}

        [data-testid="stSidebarUserContent"] [data-testid="stLayoutWrapper"]:has(> .st-key-sidebar_bottom) {{
            margin-top: auto !important;
            width: 100% !important;
        }}
        .st-key-sidebar_bottom {{
            margin-top: auto !important;
            width: 100% !important;
            padding-top: 8px !important;
            border-top: 1px solid {BORDER} !important;
            display: flex !important;
            flex-direction: column !important;
            align-items: flex-start !important;
            gap: 2px !important;
        }}

        .hero-brand {{
            font-size: 2.8rem;
            font-weight: 800;
            line-height: 1.1;
            letter-spacing: -0.8px;
            margin-bottom: 4px;
        }}
        .hero-brand .askly-orange {{ color: {ACCENT}; }}
        .hero-brand .askly-dark {{ color: {TEXT_MAIN}; }}
        .hero-sub {{
            font-size: 1.1rem;
            font-weight: 700;
            color: {TEXT_MAIN};
            display: inline-block;
            padding-bottom: 4px;
            border-bottom: 3px solid {ACCENT};
            margin-bottom: 18px;
        }}
        .brand-title {{
            font-size: 2.15rem;
            font-weight: 800;
            color: {TEXT_MAIN};
            margin-bottom: 4px;
            letter-spacing: -0.5px;
        }}
        .callout-card {{
            background: {CALLOUT_BG};
            border: 1px solid {CALLOUT_BD};
            border-radius: 14px;
            padding: 14px 20px;
            margin: 8px 0 18px 0;
            color: {TEXT_MAIN};
            font-size: {BODY_SIZE};
        }}
        .attention-box {{
            background: {"#303236" if colors["IS_DARK"] else "#F3F0FF"};
            border: 1.5px solid #8B5CF6;
            border-left: 5px solid #6D28D9;
            border-radius: 12px;
            padding: 14px 18px;
            margin: 8px 0 16px 0;
            color: {"#F1F3F4" if colors["IS_DARK"] else "#2E1065"};
            font-size: 0.96rem;
            line-height: 1.55;
        }}
        .upload-banner {{
            background: {UPLOAD_BG};
            border: 2px dashed {UPLOAD_BD};
            border-radius: 18px;
            padding: 24px 24px 18px 24px;
            margin: 6px 0 14px 0;
            text-align: center;
            font-size: {BODY_SIZE};
            color: {TEXT_MAIN};
        }}

        [data-testid="stMain"] .stButton > button[kind="primary"],
        [data-testid="stMain"] [data-testid="stDownloadButton"] > button {{
            background-color: {ACCENT} !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 999px !important;
            font-weight: 600 !important;
            font-size: {BODY_SIZE} !important;
            padding: 0.45rem 1.25rem !important;
        }}
        [data-testid="stMain"] .stButton > button[kind="primary"]:hover,
        [data-testid="stMain"] [data-testid="stDownloadButton"] > button:hover {{
            background-color: {ACCENT_HOVER} !important;
        }}
        [data-testid="stMain"] .stButton > button[kind="secondary"] {{
            background-color: {SEC_BTN_BG} !important;
            color: {SEC_BTN_FG} !important;
            border: 1px solid {BORDER} !important;
            border-radius: 999px !important;
            font-weight: 500 !important;
            font-size: {BODY_SIZE} !important;
        }}
        [data-testid="stMain"] .stButton > button[kind="secondary"]:hover {{
            border-color: {ACCENT} !important;
            color: {ACCENT} !important;
        }}

        [data-testid="stMain"] [data-testid="stFileUploaderDropzone"] {{
            background-color: transparent !important;
            border: 1.5px dashed {UPLOAD_BD} !important;
            border-radius: 14px !important;
        }}
        [data-testid="stMain"] [data-testid="stFileUploaderDropzone"] button {{
            background-color: {ACCENT} !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 999px !important;
            font-weight: 600 !important;
        }}
        [data-testid="stMain"] [data-testid="stFileUploaderDropzone"] button:hover {{
            background-color: {ACCENT_HOVER} !important;
        }}

        .askly-foot {{
            text-align: center;
            font-size: 12.5px;
            color: {TEXT_MUTED};
            padding: 20px 0 10px 0;
        }}

        .st-key-unified_topic_box {{
            background: {INPUT_BG} !important;
            border: 1px solid {BORDER} !important;
            border-radius: 12px !important;
            padding: 2px 6px 2px 4px !important;
            margin-bottom: 10px !important;
        }}
        .st-key-unified_topic_box:focus-within {{
            border-color: {ACCENT} !important;
            box-shadow: 0 0 0 1px {ACCENT} !important;
        }}
        .st-key-unified_topic_box [data-testid="stHorizontalBlock"] {{
            gap: 0 !important;
            align-items: center !important;
        }}
        .stApp .st-key-unified_topic_box [data-testid="stTextInputRootElement"],
        .stApp .st-key-unified_topic_box input {{
            border: none !important;
            background: transparent !important;
            box-shadow: none !important;
        }}
        .stApp .st-key-unified_topic_box button[data-testid="stPopoverButton"] {{
            border: none !important;
            background: transparent !important;
            border-radius: 8px !important;
            min-height: 36px !important;
            padding: 0 10px !important;
            font-size: 1.25rem !important;
            font-weight: 700 !important;
            color: {ACCENT} !important;
            box-shadow: none !important;
        }}
        .stApp .st-key-unified_topic_box button[data-testid="stPopoverButton"]:hover {{
            background: {HOVER_BG} !important;
        }}

        .chat-row {{
            display: flex;
            width: 100%;
            margin: 8px 0 2px 0;
        }}
        .chat-row.user {{ justify-content: flex-end; }}
        .chat-row.assistant {{ justify-content: flex-start; }}
        .chat-bubble {{
            max-width: 78%;
            padding: 13px 18px;
            border-radius: 16px;
            font-size: {BUBBLE_SIZE};
            line-height: 1.6;
            word-wrap: break-word;
        }}
        .chat-bubble.user {{
            background-color: {USER_BUBBLE_BG};
            color: {USER_BUBBLE_FG};
            border: 1px solid {USER_BUBBLE_BD};
            border-bottom-right-radius: 4px;
        }}
        [class*="st-key-botmsg_"],
        .chat-bubble.assistant {{
            background-color: {BOT_BUBBLE_BG};
            color: {BOT_BUBBLE_FG};
            border: 1px solid {BORDER};
            border-bottom-left-radius: 4px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.06);
        }}

        [class*="st-key-botmsg_"] {{
            border-radius: 16px;
            padding: 13px 18px;
            margin-top: 8px;
            font-size: {BUBBLE_SIZE};
        }}
        .chat-bubble.user {{ white-space: pre-wrap; }}

        /* Tight, Symmetric Action Bar */
        [class*="st-key-act_bar_"] [data-testid="stHorizontalBlock"],
        [class*="st-key-uact_bar_"] [data-testid="stHorizontalBlock"] {{
            gap: 0 !important;
            display: flex !important;
            flex-direction: row !important;
            flex-wrap: nowrap !important;
            align-items: center !important;
            justify-content: flex-start !important;
            width: fit-content !important;
            margin: 2px 0 10px 0 !important;
        }}
        [class*="st-key-uact_bar_"] {{
            display: flex !important;
            justify-content: flex-end !important;
            width: 100% !important;
        }}
        [class*="st-key-act_bar_"] [data-testid="stColumn"],
        [class*="st-key-uact_bar_"] [data-testid="stColumn"] {{
            width: 32px !important;
            min-width: 32px !important;
            max-width: 32px !important;
            flex: 0 0 32px !important;
            padding: 0 !important;
            margin: 0 !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            overflow: hidden !important;
        }}
        [class*="st-key-act_bar_"] [data-testid="stElementContainer"],
        [class*="st-key-uact_bar_"] [data-testid="stElementContainer"] {{
            width: 32px !important;
            margin: 0 !important;
            padding: 0 !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
        }}
        [class*="st-key-act_bar_"] iframe,
        [class*="st-key-uact_bar_"] iframe {{
            width: 32px !important;
            max-width: 32px !important;
            height: 28px !important;
            display: block !important;
            margin: 0 !important;
            padding: 0 !important;
            border: none !important;
        }}
        [class*="st-key-act_bar_"] button,
        [class*="st-key-act_bar_"] [data-testid="stPopover"] > button,
        [class*="st-key-uact_bar_"] button {{
            border: none !important;
            background: transparent !important;
            box-shadow: none !important;
            padding: 0 !important;
            margin: 0 !important;
            min-height: 28px !important;
            height: 28px !important;
            width: 30px !important;
            min-width: 30px !important;
            color: {TEXT_MUTED} !important;
            border-radius: 6px !important;
            font-size: 16px !important;
            line-height: 1 !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
        }}
        [class*="st-key-act_bar_"] button:hover,
        [class*="st-key-act_bar_"] [data-testid="stPopover"] > button:hover,
        [class*="st-key-uact_bar_"] button:hover {{
            background: {HOVER_BG} !important;
            color: {TEXT_MAIN} !important;
        }}
        [class*="st-key-act_bar_"] button[kind="primary"] {{
            color: {ACCENT} !important;
            background: transparent !important;
        }}
        [class*="st-key-act_bar_"] [data-testid="stPopover"] svg:last-child {{
            display: none !important;
        }}

        .askly-thinking {{
            display: inline-flex;
            align-items: center;
            gap: 9px;
            padding: 10px 16px;
            background: {BG_CARD};
            border: 1px solid {BORDER};
            border-radius: 16px;
            border-bottom-left-radius: 4px;
            font-size: {BODY_SIZE};
            color: {TEXT_MAIN};
            margin: 8px 0;
        }}
        .askly-dot {{
            width: 9px;
            height: 9px;
            border-radius: 50%;
            background: {ACCENT};
            animation: asklyPulse 1.1s infinite ease-in-out;
        }}
        .askly-shimmer {{
            background: linear-gradient(90deg, {TEXT_MUTED} 0%, #B4A3F8 50%, {TEXT_MUTED} 100%);
            background-size: 200% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: asklyShimmer 1.5s linear infinite;
            font-weight: 500;
        }}
        @keyframes asklyPulse {{
            0%, 100% {{ transform: scale(0.75); opacity: 0.45; }}
            50% {{ transform: scale(1.25); opacity: 1; }}
        }}
        @keyframes asklyShimmer {{
            0% {{ background-position: 200% center; }}
            100% {{ background-position: -200% center; }}
        }}

        [data-testid="stChatInput"] > div {{
            border: 1.5px solid {ACCENT} !important;
            border-radius: 999px !important;
            background: {INPUT_BG} !important;
        }}
        [data-testid="stChatInput"] textarea {{
            color: {TEXT_MAIN} !important;
        }}

        /* "New chat" stands out at the top of the menu */
        section[data-testid="stSidebar"] .st-key-new_chat_ask_btn button[data-testid^="stBaseButton-"] {{
            border: 1px solid {BORDER} !important;
            background: {BG_CARD} !important;
            font-weight: 600 !important;
            margin-bottom: 8px;
        }}
        /* Recent chats: name and delete button stay on one line */
        .st-key-history_box [data-testid="stHorizontalBlock"] {{
            flex-direction: row !important; flex-wrap: nowrap !important;
        }}
        .st-key-history_box [data-testid="stColumn"]:first-child {{
            flex: 1 1 0 !important; min-width: 0 !important; width: auto !important;
        }}
        .st-key-history_box [data-testid="stColumn"]:last-child {{
            flex: 0 0 34px !important; min-width: 34px !important; width: 34px !important;
        }}
        .st-key-history_box button p {{
            white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
        }}

        /* Glass bubbles: tabs and small option rows */
        .stApp [role="tablist"] {{
            gap: 10px !important; flex-wrap: wrap; border: 0 !important;
            box-shadow: none !important; padding: 6px 2px 10px 2px;
        }}
        .stApp [data-baseweb="tab-highlight"], .stApp [data-baseweb="tab-border"],
        .stApp .react-aria-SelectionIndicator {{ display: none !important; }}
        .stApp [role="tablist"] [role="tab"],
        .st-key-av_color [role="radiogroup"] label,
        .st-key-av_face [role="radiogroup"] label,
        .st-key-av_topper [role="radiogroup"] label {{
            height: auto !important; margin: 0 !important; padding: 8px 18px !important;
            border-radius: 999px !important; border: 1px solid {ACCENT}55 !important;
            background: linear-gradient(135deg, {BG_CARD}E6, {ACCENT}1F) !important;
            backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.10), inset 0 1px 0 rgba(255,255,255,0.35);
        }}
        .stApp [role="tablist"] [role="tab"][aria-selected="true"],
        .st-key-av_color [role="radiogroup"] label:has(input:checked),
        .st-key-av_face [role="radiogroup"] label:has(input:checked),
        .st-key-av_topper [role="radiogroup"] label:has(input:checked) {{
            border: 1.5px solid {ACCENT} !important;
            background: linear-gradient(135deg, {ACCENT}40, {ACCENT}26) !important;
        }}

        /* Glass effect on main action buttons */
        .stApp main button[data-testid="stBaseButton-primary"] {{
            border-radius: 999px !important;
            border: 1.5px solid {ACCENT} !important;
            background: linear-gradient(135deg, {ACCENT}59, {ACCENT}26) !important;
            backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
            box-shadow: 0 4px 14px {ACCENT}40, inset 0 1px 0 rgba(255,255,255,0.55) !important;
            color: {TEXT_MAIN} !important;
        }}
        .stApp main button[data-testid="stBaseButton-primary"]:hover {{
            background: linear-gradient(135deg, {ACCENT}80, {ACCENT}40) !important;
        }}
        .stApp main button[data-testid="stBaseButton-primary"] p {{
            color: {TEXT_MAIN} !important;
        }}

        /* Every spinner: pulsing dot and shimmering text */
        [data-testid="stSpinner"] i, [data-testid="stSpinnerIcon"] {{
            width: 14px !important; height: 14px !important; min-width: 14px;
            border: 0 !important; border-radius: 50% !important;
            background: {ACCENT} !important;
            animation: asklyPulse 1s ease-in-out infinite !important;
        }}
        [data-testid="stSpinner"] p {{
            background: linear-gradient(90deg, {TEXT_MUTED} 25%, {ACCENT} 50%, {TEXT_MUTED} 75%);
            background-size: 200% auto;
            -webkit-background-clip: text; background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: asklyShimmer 1.5s linear infinite;
            font-weight: 500;
        }}

        /* Bot reply and error boxes only as wide as their text */
        .stApp [class*="st-key-botmsg_"],
        .stApp main [data-testid="stElementContainer"]:has([data-testid="stAlert"]) {{
            width: fit-content !important; max-width: 100% !important;
        }}
        .stApp [class*="st-key-botmsg_"] {{
            border-radius: 18px 18px 18px 4px !important;
            border: 1px solid {ACCENT}40 !important;
            background: linear-gradient(135deg, {BG_CARD}, {ACCENT}12) !important;
        }}
        /* Upload button: glass */
        .stApp [data-testid="stFileUploaderDropzone"] button {{ border-radius: 999px !important; }}
        .stApp main [data-testid="stFileUploaderDropzone"] button {{
            border: 1.5px solid {ACCENT} !important;
            background: linear-gradient(135deg, {ACCENT}59, {ACCENT}26) !important;
            backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
            box-shadow: 0 4px 14px {ACCENT}40, inset 0 1px 0 rgba(255,255,255,0.55) !important;
            color: {TEXT_MAIN} !important;
        }}
        /* Chat bar: glass with a soft glow */
        .stApp [data-testid="stChatInput"] > div {{
            border: 1.5px solid {ACCENT}80 !important;
            background: linear-gradient(135deg, {INPUT_BG}, {ACCENT}14) !important;
            backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
            box-shadow: 0 6px 22px {ACCENT}2E, inset 0 1px 0 rgba(255,255,255,0.45) !important;
            padding-top: 4px; padding-bottom: 4px;
        }}
        .stApp [data-testid="stChatInput"] > div:focus-within {{
            border-color: {ACCENT} !important;
            box-shadow: 0 0 0 3px {ACCENT}33, 0 8px 26px {ACCENT}40 !important;
        }}
        .stApp [data-testid="stChatInput"] > div div {{ background-color: transparent !important; }}
        .stApp [data-testid="stChatInputSubmitButton"] {{
            border-radius: 50% !important;
            background: {ACCENT} !important; color: #FFFFFF !important;
        }}
        .stApp [data-testid="stChatInputSubmitButton"]:disabled {{ opacity: 0.45; }}

        /* Settings: one glass card per section */
        .stApp [class*="st-key-set_card_"] {{
            border: 1px solid {ACCENT}40 !important; border-radius: 20px !important;
            background: linear-gradient(135deg, {BG_CARD}, {ACCENT}12) !important;
            box-shadow: 0 8px 24px {ACCENT}1F, inset 0 1px 0 rgba(255,255,255,0.35);
            padding: 16px 18px !important; margin-bottom: 6px;
        }}
        .set-title {{ font-weight: 700; font-size: 1.05rem; color: {TEXT_MAIN}; }}
        .stApp [class*="st-key-set_card_"] .react-aria-ComboBox > div,
        .stApp [class*="st-key-set_card_"] [data-testid="stTextInputRootElement"] {{ border-radius: 12px !important; }}

        /* One glass style for all other buttons */
        .stApp main [data-testid="stBaseButton-secondary"],
        .stApp main [data-testid^="stBaseLinkButton"],
        .stApp main [data-testid="stDownloadButton"] button {{
            border-radius: 999px !important;
            border: 1px solid {ACCENT}66 !important;
            background: linear-gradient(135deg, {BG_CARD}, {ACCENT}21) !important;
            backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
            box-shadow: 0 4px 12px {ACCENT}26, inset 0 1px 0 rgba(255,255,255,0.45) !important;
            transition: transform .15s ease, box-shadow .15s ease;
        }}
        .stApp main [data-testid="stBaseButton-secondary"]:hover,
        .stApp main [data-testid^="stBaseLinkButton"]:hover,
        .stApp main [data-testid="stDownloadButton"] button:hover {{
            transform: translateY(-1px); border-color: {ACCENT} !important;
        }}
        /* Small icons under chat messages stay plain */
        .stApp main [class*="st-key-act_bar_"] button, .stApp main [class*="st-key-uact_bar_"] button {{
            border: 0 !important; background: transparent !important; box-shadow: none !important;
        }}
        /* Cards */
        .stApp .callout-card, .stApp .upload-banner,
        .stApp main [data-testid="stFileUploaderDropzone"] {{
            border-radius: 20px !important;
            box-shadow: 0 8px 24px {ACCENT}1F, inset 0 1px 0 rgba(255,255,255,0.35);
        }}
        /* Floating New Chat button on Home */
        .stApp .st-key-home_new_chat {{
            position: fixed; bottom: 36px; left: calc(50vw - 115px);
            width: 230px !important; z-index: 50;
        }}
        .stApp:has([data-testid="stSidebar"]) .st-key-home_new_chat {{ left: calc(50vw + 35px); }}
        .stApp:has([data-testid="stSidebar"][aria-expanded="false"]) .st-key-home_new_chat {{ left: calc(50vw - 115px); }}
        .stApp main .st-key-home_new_chat button[data-testid="stBaseButton-secondary"] {{
            width: 100%; min-height: 50px; font-weight: 700;
            border: 1.5px solid {ACCENT} !important;
            box-shadow: 0 10px 28px {ACCENT}59, inset 0 1px 0 rgba(255,255,255,0.55) !important;
        }}
        /* Stronger glass shine on action buttons */
        .stApp main button[data-testid="stBaseButton-primary"],
        .stApp main button[data-testid="stBaseButton-secondary"]:not([aria-label]) {{
            background-image: linear-gradient(180deg, rgba(255,255,255,0.65) 0%, rgba(255,255,255,0.10) 48%, {ACCENT}40 100%) !important;
            background-color: {ACCENT}40 !important;
            box-shadow: 0 8px 20px {ACCENT}59, inset 0 2px 1px rgba(255,255,255,0.85), inset 0 -3px 8px {ACCENT}59 !important;
        }}
        .stApp main [class*="st-key-act_bar_"] button, .stApp main [class*="st-key-uact_bar_"] button {{
            background: transparent !important; box-shadow: none !important;
        }}

        /* Purple home page */
        .stApp {{
            background-image: radial-gradient(circle at 100% 0%, {ACCENT}26, transparent 38%),
                              radial-gradient(circle at 30% 100%, {ACCENT}17, transparent 35%) !important;
        }}
        .welcome {{ margin-top: 34px; text-align: center; font-size: clamp(2rem, 4.5vw, 3.4rem); font-weight: 800; line-height: 1.2; color: {TEXT_MAIN}; }}
        .welcome span {{ color: {ACCENT}; }}
        .welcome-sub {{ text-align: center; font-size: 1.15rem; color: {TEXT_MUTED}; margin: 4px 0 14px 0; }}
        .stApp .st-key-home_chips button {{ min-height: 52px; font-weight: 600; white-space: nowrap; }}
        .stApp .st-key-home_chips button p {{ font-size: 0.9rem !important; }}
        .stApp .st-key-home_chips [data-testid="stIconMaterial"] {{ color: {ACCENT} !important; }}
        .stApp .st-key-home_upload {{
            border: 1px solid {ACCENT}30; border-radius: 22px; padding: 16px; margin-top: 10px;
            background: {BG_CARD}CC; box-shadow: 0 10px 30px {ACCENT}1F;
        }}
        .upload-head {{ text-align: center; }}
        .upload-head b {{ font-size: 1.25rem; }}
        .upload-icon {{ font-size: 2.2rem; }}
        .stApp .st-key-home_upload [data-testid="stFileUploaderDropzone"] {{
            border: 2px dashed {ACCENT}80 !important; justify-content: center; box-shadow: none;
        }}
        .stApp .st-key-theme_toggle {{ position: fixed; top: 14px; right: 18px; z-index: 999999; width: auto !important; }}
        .stApp main .st-key-home_chips button[data-testid="stBaseButton-secondary"] {{
            background-image: none !important; background-color: {BG_CARD} !important;
            border: 1px solid {ACCENT}40 !important; box-shadow: 0 6px 16px {ACCENT}26 !important;
        }}
    </style>
    """, unsafe_allow_html=True)
