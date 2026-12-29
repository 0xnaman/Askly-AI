"""The code screen."""
import streamlit as st

from utils.ai import ask_ai
from utils.safe import friendly
from utils.state import effective_answer_lang, tr

def show():
    ans_lang = effective_answer_lang()
    st.markdown(f'<div class="brand-title">💻 {tr("code_head")}</div>', unsafe_allow_html=True)
    st.caption(tr("code_sub"))
    idea = st.text_area(tr("code_idea"), placeholder=tr("code_ph"))
    lang = st.selectbox(tr("code_lang"), ["Python", "C", "C++", "Java", "JavaScript", "HTML/CSS", "SQL"])
    if st.button(tr("code_btn"), type="primary"):
        if idea.strip():
            with st.spinner(tr("thinking")):
                prompt = (
                    f"Write complete, clean, working {lang} code for: {idea}. "
                    f"Then explain it line by line in simple {ans_lang} "
                    f"for a {st.session_state.student_level} student."
                )
                try:
                    st.session_state["code_out"] = ask_ai(prompt)
                except Exception as e:
                    st.error(friendly(e))
        else:
            st.warning(tr("code_idea"))
    if st.session_state["code_out"]:
        st.markdown(st.session_state["code_out"])
