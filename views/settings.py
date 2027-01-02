"""The settings screen."""
import streamlit as st

from utils.avatar import render_bot_avatar_svg
from utils.config import ANSWER_LANGUAGES, BOT_COLORS, FEEDBACK_URL, LANGUAGES, LEVELS, TEXT_SIZE_MAP
from utils.state import tr

def show():
    if st.session_state.get("editing_avatar"):
        if st.button(f"← {tr('set_head')}", key="back_from_avatar"):
            st.session_state["editing_avatar"] = False
            st.rerun()

        st.markdown(f'<div class="brand-title">{tr("bot_title")}</div>', unsafe_allow_html=True)
        with st.container(border=True):
            pv1, pv2, pv3 = st.columns([1, 1.5, 1])
            with pv2:
                if st.session_state.get("avatar_custom_img"):
                    st.image(st.session_state["avatar_custom_img"], width=130)
                else:
                    st.markdown(
                        f'<div style="display:flex;justify-content:center;">{render_bot_avatar_svg(st.session_state["avatar_color"], st.session_state["avatar_face"], st.session_state["avatar_topper"], 130)}</div>',
                        unsafe_allow_html=True,
                    )

            st.session_state["bot_name"] = st.text_input(tr("set_bot"), value=st.session_state["bot_name"], key="av_bot_name")

            new_color = st.radio(
                tr("bot_colour"),
                list(BOT_COLORS.keys()),
                index=list(BOT_COLORS.keys()).index(st.session_state["avatar_color"]),
                horizontal=True,
                key="av_color",
            )
            new_face = st.radio(
                tr("bot_face"),
                ["Happy", "Cool", "Calm"],
                index=["Happy", "Cool", "Calm"].index(st.session_state["avatar_face"]),
                horizontal=True,
                key="av_face",
            )
            new_topper = st.radio(
                tr("bot_topper"),
                ["Antenna", "Cap", "Headphones"],
                index=["Antenna", "Cap", "Headphones"].index(st.session_state["avatar_topper"]),
                horizontal=True,
                key="av_topper",
            )

            own_pic = st.file_uploader(
                tr("bot_own_pic"),
                type=["png", "jpg", "jpeg", "webp"],
                key="av_own_pic",
            )
            if own_pic is not None:
                st.session_state["avatar_custom_img"] = own_pic.getvalue()

            st.session_state["avatar_color"] = new_color
            st.session_state["avatar_face"] = new_face
            st.session_state["avatar_topper"] = new_topper

            if st.session_state.get("avatar_custom_img") and st.button("Remove custom picture", key="av_rm_pic"):
                st.session_state["avatar_custom_img"] = None
                st.rerun()

            if st.button(tr("bot_save"), type="primary", use_container_width=True, key="av_save"):
                st.session_state["editing_avatar"] = False
                st.toast(tr("bot_saved"), icon="✅")  # stays visible after the reload
                st.rerun()
    else:
        st.markdown(f'<div class="brand-title">⚙️ {tr("set_head")}</div>', unsafe_allow_html=True)
        with st.container(border=True, key="set_card_lang"):
            st.markdown('<div class="set-title">🌐 Language &amp; Study</div>', unsafe_allow_html=True)
            a1, a2 = st.columns(2)
            with a1:
                new_app_lang = st.selectbox(
                    tr("set_app_lang"),
                    LANGUAGES,
                    index=LANGUAGES.index(st.session_state["app_lang"]) if st.session_state["app_lang"] in LANGUAGES else 0,
                    key="set_app_lang_sel",
                )
                if new_app_lang != st.session_state["app_lang"]:
                    st.session_state["app_lang"] = new_app_lang
                    st.rerun()
            with a2:
                st.session_state["answer_lang"] = st.selectbox(
                    tr("set_ans_lang"),
                    ANSWER_LANGUAGES,
                    index=ANSWER_LANGUAGES.index(st.session_state["answer_lang"]) if st.session_state["answer_lang"] in ANSWER_LANGUAGES else 0,
                    key="set_ans_lang_sel",
                )
            st.session_state["student_level"] = st.selectbox(
                tr("set_level"),
                LEVELS,
                index=LEVELS.index(st.session_state["student_level"]) if st.session_state["student_level"] in LEVELS else LEVELS.index("Class 10"),
                key="set_lvl_sel",
            )
            st.session_state["general_q"] = st.toggle(
                tr("set_gen"),
                value=st.session_state["general_q"],
                key="set_gen_tgl",
            )
        with st.container(border=True, key="set_card_look"):
            st.markdown('<div class="set-title">🎨 Appearance</div>', unsafe_allow_html=True)
            b1, b2 = st.columns(2)
            with b1:
                new_theme = st.selectbox(
                    tr("set_theme"),
                    ["Light", "Dark"],
                    index=0 if st.session_state["theme_mode"] == "Light" else 1,
                    format_func=lambda x: tr("theme_light") if x == "Light" else tr("theme_dark"),
                    key="set_theme_sel",
                )
                if new_theme != st.session_state["theme_mode"]:
                    st.session_state["theme_mode"] = new_theme
                    st.rerun()
            with b2:
                new_size = st.selectbox(
                    tr("set_text_size"),
                    list(TEXT_SIZE_MAP.keys()),
                    index=list(TEXT_SIZE_MAP.keys()).index(st.session_state["text_size"]),
                    key="set_size_sel",
                )
                if new_size != st.session_state["text_size"]:
                    st.session_state["text_size"] = new_size
                    st.rerun()
        with st.container(border=True, key="set_card_ai"):
            st.markdown('<div class="set-title">✨ AI Replies</div>', unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            with c1:
                st.session_state["reply_style"] = st.selectbox(
                    tr("set_style"),
                    ["Short", "Moderate", "Detailed"],
                    index=["Short", "Moderate", "Detailed"].index(st.session_state["reply_style"])
                    if st.session_state["reply_style"] in ["Short", "Moderate", "Detailed"] else 1,
                    key="set_style_sel",
                )
            with c2:
                st.session_state["ai_engine"] = st.selectbox(
                    tr("set_speed"),
                    ["Auto", "Fast Mode", "Standard Mode"],
                    index=["Auto", "Fast Mode", "Standard Mode"].index(st.session_state["ai_engine"])
                    if st.session_state["ai_engine"] in ["Auto", "Fast Mode", "Standard Mode"] else 0,
                    key="set_speed_sel",
                )
        with st.container(border=True, key="set_card_bot"):
            st.markdown('<div class="set-title">🤖 My Bot</div>', unsafe_allow_html=True)
            st.session_state["bot_name"] = st.text_input(
                tr("set_bot"),
                value=st.session_state["bot_name"],
                key="set_bot_in",
            )
            if st.button(f"🤖  {tr('set_avatar')}  →  Custom", use_container_width=True, key="open_avatar_btn"):
                st.session_state["editing_avatar"] = True
                st.rerun()
        st.link_button(tr("set_fb"), FEEDBACK_URL, use_container_width=True)
