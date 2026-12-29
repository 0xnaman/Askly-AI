"""The home screen."""
import streamlit as st

from utils.ai import ask_ai, call_gemini
from utils.chats import start_new_chat
from utils.files import extract_docx, extract_pdf
from utils.mindmap import extract_svg, render_mindmap_svg
from utils.safe import friendly
from utils.state import effective_answer_lang, tr
from utils.style import logo_path, theme_colors
from utils.widgets import show_logo

def show():
    ans_lang = effective_answer_lang()
    st.button("＋  New Chat", key="home_new_chat", on_click=start_new_chat)
    colors = theme_colors()
    TEXT_MUTED = colors["TEXT_MUTED"]
    if logo_path():
        with st.container(key="hero_logo_box"):
            show_logo()
    else:
        st.markdown(
            '<div style="font-size:2rem;line-height:1;margin-bottom:4px;">🎓</div>'
            '<div class="hero-brand"><span class="askly-orange">Askly</span> <span class="askly-dark">AI</span></div>',
            unsafe_allow_html=True,
        )
    st.markdown(f'<div class="hero-sub">{tr("learning_partner")}</div>', unsafe_allow_html=True)

    st.markdown(
        f'<div class="callout-card">✨ <b>{tr("tagline")}</b><br>'
        f'<span style="color:{TEXT_MUTED};font-size:0.96rem;">{tr("home_sub")}</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="upload-banner">'
        f'<div style="font-size:1.8rem;margin-bottom:6px;">☁️</div>'
        f'<b>{tr("upload_title")}</b><br>'
        f'<span style="font-size:0.94rem;color:{TEXT_MUTED};">{tr("upload_sub")}</span>'
        f'</div>',
        unsafe_allow_html=True,
    )
    uploaded = st.file_uploader(
        "Chapter upload",
        type=["pdf", "docx", "png", "jpg", "jpeg", "webp"],
        label_visibility="collapsed",
    )

    # Read a file only once; a new chapter clears the old notes and mind map.
    if uploaded is not None and uploaded.file_id != st.session_state.get("chapter_id"):
        try:
            text, data, mime = "", None, None
            if uploaded.name.lower().endswith(".pdf"):
                text = extract_pdf(uploaded)
                if len(text) < 200:  # scanned pages: let the AI read the PDF itself
                    text, data, mime = "", uploaded.getvalue(), "application/pdf"
            elif uploaded.name.lower().endswith(".docx"):
                text = extract_docx(uploaded)
            else:
                data, mime = uploaded.getvalue(), uploaded.type
            st.session_state.update(chapter_text=text, chapter_img=data, chapter_mime=mime,
                                    chapter_name=uploaded.name, chapter_id=uploaded.file_id,
                                    notes_out="", mindmap_out="")
        except Exception as e:
            st.error(friendly(e))
    if st.session_state.get("chapter_name"):
        st.success(f"Loaded: **{st.session_state['chapter_name']}**")

    if st.session_state.get("chapter_name"):
        c1, c2, c3 = st.columns(3)
        do_notes = c1.button(f"📘 {tr('btn_notes')}", type="primary", use_container_width=True)
        do_mm = c2.button(f"🧠 {tr('btn_mm')}", type="primary", use_container_width=True)
        if c3.button(f"📝 {tr('btn_give_test')}", use_container_width=True):
            st.session_state["page"] = "My Tests"
            st.rerun()

        if do_notes:
            with st.spinner(tr("thinking")):
                prompt = (
                    f"Create crisp, exam-focused point-wise notes for a {st.session_state.student_level} student "
                    f"in {ans_lang}. Style: {st.session_state.reply_style}. "
                    f"Include definitions, key points, and formulas."
                )
                if st.session_state.get("chapter_text"):
                    prompt += f"\n\nChapter:\n{st.session_state['chapter_text'][:18000]}"
                try:
                    st.session_state["notes_out"] = ask_ai(
                        prompt,
                        st.session_state.get("chapter_img"),
                        st.session_state.get("chapter_mime"),
                    )
                except Exception as e:
                    st.error(friendly(e))

        if do_mm:
            with st.spinner(tr("thinking")):
                prompt = f"""
Create a HIGHLY DETAILED, visually rich, creative Mind Map as a single clean SVG with large canvas:
viewBox="0 0 1600 1050" width="100%".

CREATIVE DESIGN:
- Do NOT repeat the same template every time. Pick a creative background, color palette, and layout that best suits this chapter.

CRITICAL RULES:
1. NO TEXT OVERFLOW: Make each topic box WIDE (380px to 460px) and TALL enough. Use font-size="14" or "15" for bullets, max 34-38 chars per line.
2. DRAW ACTUAL DIAGRAMS & SYMBOLS (NOT JUST NAMES!): Draw clean SVG paths for circuits, graphs, structures, etc.
3. Include 5 to 6 main topic boxes. Plain readable formulas only (NO raw LaTeX).
4. Return ONLY the raw <svg>...</svg> code.

Level: {st.session_state.student_level}
Language: {ans_lang}
Topic/File: {st.session_state.get("chapter_name", "Chapter")}
"""
                if st.session_state.get("chapter_text"):
                    prompt += f"\n\nChapter Content:\n{st.session_state['chapter_text'][:14000]}"
                try:
                    raw = call_gemini(
                        prompt,
                        st.session_state.get("chapter_img"),
                        st.session_state.get("chapter_mime"),
                    )
                    svg_code = extract_svg(raw)
                    if svg_code:
                        st.session_state["mindmap_out"] = svg_code
                    else:
                        st.error("Could not generate Mind Map. Please try again.")
                except Exception as e:
                    st.error(friendly(e))

        if st.session_state.get("notes_out"):
            with st.container(border=True):
                st.subheader(f"📘 {tr('notes_head')}")
                st.markdown(st.session_state["notes_out"])

        if st.session_state.get("mindmap_out"):
            with st.container(border=True):
                mh1, mh2 = st.columns([9, 1])
                mh1.subheader(f"🧠 {tr('mm_head')}")
                mh2.download_button(
                    label="",
                    icon=":material/download:",
                    data=st.session_state["mindmap_out"].encode("utf-8"),
                    file_name="mindmap.svg",
                    mime="image/svg+xml",
                    key="mm_dl_icon",
                )
                render_mindmap_svg(st.session_state["mindmap_out"], height=780)
