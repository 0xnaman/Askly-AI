"""The ask_ai screen."""
from functools import partial
from html import escape
from urllib.parse import quote

import streamlit as st

from utils.ai import call_gemini, call_gemini_multi, stream_ai
from utils.chats import branch_chat_at, save_current_chat
from utils.config import FEEDBACK_URL, LOGO_PATH
from utils.files import extract_docx, extract_pdf, make_docx_bytes
from utils.links import read_links_in_text
from utils.safe import friendly, remove_remote_images
from utils.state import effective_answer_lang, tr
from utils.widgets import copy_button_html, loading_html, show_logo, tts_player_html

def earlier_chat(messages) -> str:
    """The last few messages, so follow-up questions make sense."""
    lines = [f"{m['role']}: {m['content'][:1500]}" for m in messages[-6:]]
    return ("Earlier conversation:\n" + "\n".join(lines) + "\n\n") if lines else ""


def show():
    ans_lang = effective_answer_lang()
    if LOGO_PATH and st.session_state.bot_name == "Askly AI":
        with st.container(key="hero_logo_box"):
            show_logo()
    else:
        st.markdown(f'<div class="brand-title">{escape(st.session_state.bot_name)}</div>', unsafe_allow_html=True)

    history = st.session_state["ask_history"]
    for idx, m in enumerate(history):
        role = m["role"]
        content = m["content"]

        if role == "user":
            if st.session_state["editing_idx"] == idx:
                new_text = st.text_area("Edit message", value=content, key=f"edit_ta_{idx}", height=90)
                ec1, ec2, _ = st.columns([1.2, 1.2, 6])
                if ec1.button("Save & Send", key=f"edit_save_{idx}", type="primary"):
                    st.session_state["ask_history"] = history[:idx]
                    st.session_state["ask_history"].append({"role": "user", "content": new_text.strip()})
                    st.session_state["editing_idx"] = None
                    loader = st.empty()
                    loader.markdown(loading_html(), unsafe_allow_html=True)
                    try:
                        link_ctx = read_links_in_text(new_text)
                        full_p = (
                            f"You are helping a {st.session_state.student_level} student. "
                            f"Reply in {ans_lang}. Style: {st.session_state.reply_style}.\n\n"
                            f"{earlier_chat(history[:idx])}Question: {new_text.strip()}{link_ctx}"
                        )
                        ans = stream_ai(full_p, loader)
                        st.session_state["ask_history"].append({"role": "assistant", "content": ans})
                        save_current_chat()
                    except Exception as e:
                        st.session_state["ask_history"].append({"role": "assistant", "content": friendly(e)})
                    loader.empty()
                    st.rerun()
                if ec2.button("Cancel", key=f"edit_cancel_{idx}"):
                    st.session_state["editing_idx"] = None
                    st.rerun()
            else:
                st.markdown(
                    f'<div class="chat-row user"><div class="chat-bubble user">{escape(content)}</div></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key=f"uact_bar_{idx}"):
                    uc1, uc2 = st.columns(2)
                    with uc1:
                        copy_button_html(content, align="right")
                    with uc2:
                        if st.button("", icon=":material/edit:", key=f"u_edit_{idx}", help="Edit & resend"):
                            st.session_state["editing_idx"] = idx
                            st.rerun()
        else:
            with st.container(key=f"botmsg_{idx}"):
                st.markdown(content)
            fb_state = st.session_state["feedback_map"].get(idx)
            with st.container(key=f"act_bar_{idx}"):
                a_up, a_down, a_regen, a_copy, a_more = st.columns(5)

                with a_up:
                    if st.button(
                        "",
                        icon=":material/thumb_up:",
                        key=f"fb_up_{idx}",
                        help="Good response",
                        type="primary" if fb_state == "up" else "secondary",
                    ):
                        st.session_state["feedback_map"][idx] = None if fb_state == "up" else "up"
                        st.rerun()
                with a_down:
                    if st.button(
                        "",
                        icon=":material/thumb_down:",
                        key=f"fb_dn_{idx}",
                        help="Bad response",
                        type="primary" if fb_state == "down" else "secondary",
                    ):
                        st.session_state["feedback_map"][idx] = None if fb_state == "down" else "down"
                        st.rerun()
                with a_regen:
                    if st.button("", icon=":material/refresh:", key=f"regen_{idx}", help="Regenerate response"):
                        prev_user = next(
                            (history[j]["content"] for j in range(idx - 1, -1, -1) if history[j]["role"] == "user"),
                            "",
                        )
                        if prev_user:
                            loader = st.empty()
                            loader.markdown(loading_html(), unsafe_allow_html=True)
                            try:
                                link_ctx = read_links_in_text(prev_user)
                                full_p = (
                                    f"You are helping a {st.session_state.student_level} student. "
                                    f"Reply in {ans_lang}. Style: {st.session_state.reply_style}.\n\n"
                                    f"{earlier_chat(history[:max(idx - 1, 0)])}Question: {prev_user}{link_ctx}"
                                )
                                new_ans = stream_ai(full_p, loader)
                                st.session_state["ask_history"][idx]["content"] = new_ans
                                save_current_chat()
                            except Exception as e:
                                st.error(friendly(e))
                            loader.empty()
                            st.rerun()
                with a_copy:
                    copy_button_html(content, align="left")
                with a_more:
                    with st.popover("", icon=":material/more_horiz:", help="More options"):
                        if st.button("Branch in new chat", icon=":material/call_split:", key=f"br_{idx}", use_container_width=True):
                            branch_chat_at(idx)
                            st.rerun()
                        if st.button("Listen", icon=":material/volume_up:", key=f"ls_{idx}", use_container_width=True):
                            st.session_state["listen_idx"] = None if st.session_state["listen_idx"] == idx else idx
                            st.rerun()
                        st.download_button(
                            "Export to Docs",
                            icon=":material/description:",
                            data=partial(make_docx_bytes, content),  # made only on click
                            on_click="ignore",
                            file_name="askly_response.docx",
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            key=f"doc_{idx}",
                            use_container_width=True,
                        )
                        gmail_url = f"https://mail.google.com/mail/?view=cm&fs=1&su={quote('Askly AI Notes')}&body={quote(content[:1800])}"
                        st.link_button("Draft in Gmail", gmail_url, icon=":material/mail:", use_container_width=True)
                        st.link_button("Export to Colab", "https://colab.research.google.com/#create=true", use_container_width=True)
                        st.link_button("Export to Replit", "https://replit.com/~", use_container_width=True)
                        st.link_button("Report legal issue", FEEDBACK_URL, icon=":material/flag:", use_container_width=True)
                        if st.button("See response details", icon=":material/info:", key=f"det_{idx}", use_container_width=True):
                            st.session_state["details_idx"] = None if st.session_state["details_idx"] == idx else idx
                            st.rerun()

            if st.session_state.get("listen_idx") == idx:
                tts_player_html(content)

            if st.session_state.get("details_idx") == idx:
                words = len(content.split())
                chars = len(content)
                st.caption(f"Details: **{words} words** • **{chars} characters** • Language: **{ans_lang}**")

    prompt_data = st.chat_input(
        tr("ask_placeholder"),
        accept_file="multiple",
        accept_audio=True,
        file_type=["pdf", "docx", "png", "jpg", "jpeg", "webp", "txt"],
    )

    if prompt_data and (prompt_data.text.strip() or prompt_data.files or prompt_data.audio):
        user_q = prompt_data.text.strip()
        attached_files = prompt_data.files or []

        if prompt_data.audio:  # spoken doubt: turn it into text first
            try:
                with st.spinner("Aapki awaaz sun rahe hain..."):
                    spoken = call_gemini(
                        "Write down exactly what is said in this audio, in the same language. "
                        "Reply with only those words. If nothing is said, reply with nothing.",
                        prompt_data.audio.getvalue(), "audio/wav").strip()
            except Exception as e:
                st.error(friendly(e))
                return
            user_q = f"{user_q} {spoken}".strip()
            if not user_q and not attached_files:
                st.warning("Awaaz saaf nahi aayi. Dobara bolein.")
                return

        shown_text = user_q
        if attached_files:
            names = ", ".join(f.name for f in attached_files)
            shown_text = (f"{user_q}\n\n" if user_q else "") + f"📎 {names}"

        st.session_state["ask_history"].append({"role": "user", "content": shown_text})
        st.markdown(
            f'<div class="chat-row user"><div class="chat-bubble user">{escape(shown_text)}</div></div>',
            unsafe_allow_html=True,
        )

        loader = st.empty()
        loader.markdown(loading_html(), unsafe_allow_html=True)

        try:
            link_context = read_links_in_text(user_q)

            images, extra_text = [], ""
            for f in attached_files:
                lname = f.name.lower()
                if lname.endswith(".pdf"):
                    pdf_text = extract_pdf(f)
                    if len(pdf_text) < 200:  # scanned pages: let the AI see them
                        images.append(f)
                    else:
                        extra_text += f"\n\n[PDF: {f.name}]\n{pdf_text[:15000]}"
                elif lname.endswith(".docx"):
                    extra_text += f"\n\n[DOCX: {f.name}]\n{extract_docx(f)[:15000]}"
                elif lname.endswith(".txt"):
                    extra_text += f"\n\n[TXT: {f.name}]\n{f.getvalue().decode('utf-8', errors='ignore')[:15000]}"
                elif f.type and f.type.startswith("image/"):
                    images.append(f)

            q_final = user_q or "Please explain the attached file(s)."
            full_prompt = (
                f"You are helping a {st.session_state.student_level} student. "
                f"Reply in {ans_lang}. Style: {st.session_state.reply_style}. "
                f"If link content or attached file content is provided below, read it carefully and answer based on it.\n\n"
                f"{earlier_chat(history[:-1])}Question: {q_final}{link_context}{extra_text}"
            )

            ans = (remove_remote_images(call_gemini_multi(full_prompt, images)) if images
                   else stream_ai(full_prompt, loader))
            st.session_state["ask_history"].append({"role": "assistant", "content": ans})
            save_current_chat()
            st.rerun()
        except Exception as e:
            loader.empty()
            st.error(friendly(e))
