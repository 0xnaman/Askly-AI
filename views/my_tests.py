"""The my_tests screen."""
import time

import streamlit as st

from utils.ai import ask_ai_json, call_gemini, call_gemini_multi
from utils.config import EXAM_MARKING_DB
from utils.files import extract_docx, extract_pdf
from utils.state import effective_answer_lang, tr
from utils.widgets import live_countdown_html

def show():
    ans_lang = effective_answer_lang()
    st.markdown(f'<div class="brand-title">📝 {tr("test_head")}</div>', unsafe_allow_html=True)

    if st.session_state["active_test"] is None and st.session_state["test_result"] is None:
        st.markdown(
            '<div class="attention-box">'
            '<b>⚠️ Attention:</b><br>'
            '1. At the end of the test, please upload <b>PDF / JPG / PNG / JPEG</b> for all written questions (2, 3, 4, and 5 marks) in a <b>single document/upload</b> with proper question numbers.<br>'
            '2. Please <b>add 15 min extra to your timer</b> so you get enough time to click and upload your answer sheet images.'
            '</div>',
            unsafe_allow_html=True,
        )

        tab_new, tab_own, tab_hist = st.tabs(["Create New Test", "Upload Own Question Paper", "View our Test"])

        with tab_new:
            with st.container(border=True):
                st.subheader(tr("test_new"))
                st.markdown(
                    f"<div style='font-size:0.9rem;font-weight:500;margin-bottom:4px;'>{tr('test_topic')}</div>",
                    unsafe_allow_html=True,
                )

                with st.container(key="unified_topic_box"):
                    t_col, plus_col = st.columns([11, 1], vertical_alignment="center")
                    with t_col:
                        default_topic = st.session_state.get("test_src_name") or st.session_state.get("chapter_name", "")
                        if st.session_state.get("test_src_name"):
                            default_topic = f"📎 {st.session_state['test_src_name']}"
                        topic = st.text_input(
                            tr("test_topic"),
                            value=default_topic,
                            placeholder=tr("test_topic_ph"),
                            label_visibility="collapsed",
                        )
                    with plus_col:
                        with st.popover("+", help="PDF / DOCX / Photo"):
                            test_file = st.file_uploader(
                                "Chapter PDF / DOCX / Photo",
                                type=["pdf", "docx", "png", "jpg", "jpeg", "webp"],
                                key="test_pdf_up",
                            )
                            if test_file is not None and test_file.name != st.session_state.get("test_src_name"):
                                try:
                                    if test_file.name.lower().endswith(".pdf"):
                                        st.session_state["test_src_text"] = extract_pdf(test_file)
                                    elif test_file.name.lower().endswith(".docx"):
                                        st.session_state["test_src_text"] = extract_docx(test_file)
                                    else:
                                        txt = call_gemini(
                                            "Extract all readable text/topics from this image.",
                                            test_file.getvalue(),
                                            test_file.type,
                                        )
                                        st.session_state["test_src_text"] = txt
                                    st.session_state["test_src_name"] = test_file.name
                                    st.rerun()
                                except Exception as e:
                                    st.error(f"File error: {e}")

                d_col, hr_col, min_col = st.columns([2, 1, 1])
                diff = d_col.selectbox(tr("test_diff"), ["Easy", "Moderate", "Tough", "Mix"])
                hrs = hr_col.number_input(tr("test_hrs"), 0, 12, 0)
                mins = min_col.number_input(tr("test_min"), 0, 59, 30)

                st.markdown("**Question Counts & Word Limits:**")
                qc1, qc2, qc3, qc4, qc5 = st.columns(5)
                n_mcq = qc1.number_input("MCQ (1 mark each)", 0, 30, 5)
                n_2m = qc2.number_input("2 marks (20–40 w)", 0, 15, 2)
                n_3m = qc3.number_input("3 marks (50–80 w)", 0, 15, 1)
                n_4m = qc4.number_input("4 marks (80–120 w)", 0, 10, 0)
                n_5m = qc5.number_input("5 marks (120–180 w)", 0, 10, 1)

                if st.button(tr("test_start"), type="primary"):
                    total_sec = int(hrs) * 3600 + int(mins) * 60
                    source_text = st.session_state.get("test_src_text") or st.session_state.get("chapter_text", "")
                    clean_topic = topic.replace("📎 ", "").strip()
                    has_written = (n_2m + n_3m + n_4m + n_5m) > 0
                    if total_sec <= 0:
                        st.warning("Timer >= 1 min rakhein.")
                    elif has_written and total_sec < 16 * 60:
                        st.warning("Written questions ke liye kam se kam 16 minutes rakhein (15 min upload ke liye extra).")
                    elif not clean_topic and not source_text:
                        st.warning(tr("test_topic_ph"))
                    elif n_mcq + n_2m + n_3m + n_4m + n_5m == 0:
                        st.warning("Kam se kam 1 question select karein.")
                    else:
                        with st.spinner(tr("thinking")):
                            prompt = f"""
Create a fresh {diff} level exam paper for a {st.session_state.student_level} student in {ans_lang}.
Topic: {clean_topic or 'Uploaded Chapter'}

Use these exact word limits for ideal model answers:
- 2 marks: 20–40 words
- 3 marks: 50–80 words
- 4 marks: 80–120 words
- 5 marks: 120–180 words (about half to one page)
- MCQ: 1 mark each

Return ONLY valid JSON with this exact schema:
{{
  "title": "Short Exam Title",
  "mcqs": [
    {{
      "q": "Question text?",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "answer": 0,
      "explanation": "Short explanation."
    }}
  ],
  "written": [
    {{
      "q": "Written question text?",
      "marks": 2,
      "word_limit": "20–40 words",
      "model_answer": "Ideal answer matching word limit."
    }}
  ]
}}

Exact counts:
- mcqs: {int(n_mcq)} items (answer must be integer 0, 1, 2, or 3)
- written 2-mark questions: {int(n_2m)}
- written 3-mark questions: {int(n_3m)}
- written 4-mark questions: {int(n_4m)}
- written 5-mark questions: {int(n_5m)}
"""
                            if source_text:
                                prompt += f"\n\nSOURCE CONTENT:\n{source_text[:18000]}"
                            try:
                                data = ask_ai_json(prompt)
                                st.session_state["active_test"] = {
                                    "mode": "generated",
                                    "topic": clean_topic or data.get("title", "Uploaded Chapter"),
                                    "diff": diff,
                                    "mcqs": data.get("mcqs", []),
                                    "written": data.get("written", []),
                                }
                                st.session_state["test_end_ts"] = time.time() + total_sec
                                st.session_state["test_result"] = None
                                st.session_state["result_ready_ts"] = None
                                st.rerun()
                            except Exception as e:
                                st.error(f"Error: {e}")

        with tab_own:
            with st.container(border=True):
                st.subheader("Apna Question Paper Upload Karein")
                st.caption("Apna khud ka question paper (PDF/Image/DOCX) upload karein — hum same paper timer ke saath start karenge.")
                own_title = st.text_input("Test / Paper ka naam", value="My Question Paper", key="own_qp_title")
                own_file = st.file_uploader(
                    "Upload Question Paper (PDF / JPG / PNG / JPEG / DOCX)",
                    type=["pdf", "png", "jpg", "jpeg", "webp", "docx"],
                    key="own_qp_up",
                )
                oc1, oc2 = st.columns(2)
                o_hrs = oc1.number_input("Timer (Hours)", 0, 12, 0, key="own_hrs")
                o_mins = oc2.number_input("Timer (Minutes)", 0, 59, 45, key="own_mins")

                if st.button("Start Own Question Paper", type="primary", key="start_own_btn"):
                    total_sec = int(o_hrs) * 3600 + int(o_mins) * 60
                    if own_file is None:
                        st.warning("Pehle apna question paper upload karein.")
                    elif total_sec < 16 * 60:
                        st.warning("Kam se kam 16 minutes rakhein (last 15 min upload ke liye).")
                    else:
                        qp_text = ""
                        qp_bytes = own_file.getvalue()
                        qp_mime = own_file.type or "application/pdf"
                        if own_file.name.lower().endswith(".pdf"):
                            qp_text = extract_pdf(own_file)
                        elif own_file.name.lower().endswith(".docx"):
                            qp_text = extract_docx(own_file)
                        st.session_state["active_test"] = {
                            "mode": "own_paper",
                            "topic": own_title.strip() or own_file.name,
                            "diff": "Custom Paper",
                            "mcqs": [],
                            "written": [],
                            "qp_name": own_file.name,
                            "qp_text": qp_text,
                            "qp_bytes": qp_bytes,
                            "qp_mime": qp_mime,
                        }
                        st.session_state["test_end_ts"] = time.time() + total_sec
                        st.session_state["test_result"] = None
                        st.session_state["result_ready_ts"] = None
                        st.rerun()

        with tab_hist:
            st.subheader("View our Test (Saved History)")
            if not st.session_state["my_tests"]:
                st.info("Abhi koi purana test save nahi hai. Naya test complete karte hi yahan dikhega.")
            else:
                for idx_t, t in enumerate(reversed(st.session_state["my_tests"])):
                    with st.expander(f"📄 {t['topic']} ({t['diff']}) — {t['score_text']}  •  {t.get('date', '')}"):
                        st.markdown(t["summary"])

    elif st.session_state["active_test"] is not None:
        t = st.session_state["active_test"]
        now = time.time()
        remaining = max(0, int(st.session_state["test_end_ts"] - now))
        has_written = (t.get("mode") == "own_paper") or bool(t.get("written"))
        in_upload_phase = has_written and remaining <= 15 * 60 and remaining > 0
        time_is_up = remaining <= 0

        h1, h2 = st.columns([3, 1.5], vertical_alignment="center")
        h1.subheader(f"📝 {t['topic']} ({t['diff']})")
        with h2:
            live_countdown_html(st.session_state["test_end_ts"])

        mcq_picks = {}

        if time_is_up:
            st.error("⏰ Exam time and 15-minute upload window are over! Submitting your test now...")
            st.session_state["active_test"] = None
            st.session_state["test_end_ts"] = None
            st.session_state["result_ready_ts"] = time.time() + 300
            st.session_state["test_result"] = {
                "topic": t["topic"],
                "diff": t["diff"],
                "score_text": "Time Up (Auto-submitted)",
                "mcq_correct": 0,
                "mcq_total": len(t.get("mcqs", [])),
                "mcq_results": [],
                "written_eval": "Exam time expired before manual submission. No final answer sheet was uploaded.",
            }
            st.session_state["my_tests"].append({
                "topic": t["topic"],
                "diff": t["diff"],
                "score_text": "Auto-submitted",
                "date": time.strftime("%d %b %Y, %I:%M %p"),
                "summary": "Exam time expired before upload.",
            })
            st.rerun()

        if in_upload_phase:
            st.warning("🚨 **Exam time over — now submit your answers!** (Last 15 minutes reserved strictly for uploading your answer sheet.)")
        else:
            if t.get("mode") == "own_paper":
                with st.container(border=True):
                    st.markdown(f"**Uploaded Question Paper:** `{t['qp_name']}`")
                    if t.get("qp_mime", "").startswith("image/"):
                        st.image(t["qp_bytes"], use_container_width=True)
                    elif t.get("qp_text"):
                        st.text_area("Question Paper Text", value=t["qp_text"], height=360, disabled=True)
                    else:
                        st.download_button(
                            f"Download / Open {t['qp_name']}",
                            data=t["qp_bytes"],
                            file_name=t["qp_name"],
                            mime=t["qp_mime"],
                        )
            else:
                if t["mcqs"]:
                    st.markdown("### Part A: Multiple Choice Questions (1 mark each)")
                    for i, item in enumerate(t["mcqs"]):
                        with st.container(border=True):
                            mcq_picks[i] = st.radio(
                                f"**Q{i + 1}.** {item['q']}",
                                item["options"],
                                index=None,
                                key=f"exam_mcq_{i}",
                            )

                if t["written"]:
                    st.markdown("### Part B: Written Questions (Write on paper with question numbers)")
                    for i, item in enumerate(t["written"]):
                        m_val = int(item.get("marks", 2))
                        wl = EXAM_MARKING_DB.get(m_val, {}).get("words", item.get("word_limit", ""))
                        with st.container(border=True):
                            st.markdown(f"**W{i + 1}.** {item['q']} &nbsp; *({m_val} marks • {wl})*")

        uploaded_sheets = []
        if has_written:
            st.markdown("### 📤 Upload Answer Sheet (Single Document / Images)")
            uploaded_sheets = st.file_uploader(
                "Upload all written answers (PDF / JPG / PNG / JPEG) in one place with proper question numbers",
                type=["pdf", "png", "jpg", "jpeg", "webp"],
                accept_multiple_files=True,
                key="unified_ans_sheet",
            ) or []

        b1, b2 = st.columns(2)
        submit_clicked = b1.button(f"✅ {tr('test_submit')}", type="primary", use_container_width=True)
        cancel_clicked = b2.button(tr("test_cancel"), use_container_width=True)

        if cancel_clicked:
            st.session_state["active_test"] = None
            st.session_state["test_end_ts"] = None
            st.rerun()

        if submit_clicked:
            with st.spinner("Aapki answersheet aur mistakes analyze ho rahi hain..."):
                mcq_correct = 0
                mcq_results = []
                for i, item in enumerate(t.get("mcqs", [])):
                    right_idx = int(item.get("answer", 0))
                    right_txt = item["options"][right_idx]
                    picked = mcq_picks.get(i)
                    is_ok = (picked == right_txt)
                    if is_ok:
                        mcq_correct += 1
                    mcq_results.append({
                        "q": item["q"],
                        "picked": picked or "Not answered",
                        "correct": right_txt,
                        "is_ok": is_ok,
                        "explanation": item.get("explanation", ""),
                    })

                written_eval = ""
                if has_written:
                    if not uploaded_sheets:
                        written_eval = "No written answer sheet uploaded."
                    else:
                        if t.get("mode") == "own_paper":
                            eval_prompt = (
                                f"You are a strict, helpful exam evaluator for {st.session_state.student_level}. "
                                f"Reply in {ans_lang}. Check the student's uploaded answer sheet against their uploaded question paper.\n"
                                f"Question Paper Text (if available):\n{t.get('qp_text', '')[:10000]}\n\n"
                                f"Use standard marking & word limits:\n"
                                f"- 2 marks: 20–40 words\n- 3 marks: 50–80 words\n- 4 marks: 80–120 words\n- 5 marks: 120–180 words\n- MCQ: 1 mark each\n\n"
                                f"Provide:\n1. Question-wise marks obtained\n2. Clear mistake analysis (what is wrong or missing)\n3. Total Marks Obtained."
                            )
                        else:
                            q_list = "\n".join(
                                f"W{i+1} ({item.get('marks', 2)} marks, {EXAM_MARKING_DB.get(int(item.get('marks', 2)), {}).get('words', '')}): {item['q']} | Ideal Answer: {item.get('model_answer', '')}"
                                for i, item in enumerate(t.get("written", []))
                            )
                            eval_prompt = (
                                f"You are a strict, helpful exam evaluator for {st.session_state.student_level}. "
                                f"Reply in {ans_lang}. Read the student's single uploaded answer sheet containing answers labeled W1, W2, etc.\n\n"
                                f"QUESTIONS & KEY:\n{q_list}\n\n"
                                f"Provide:\n1. Question-wise marks obtained\n2. Detailed mistake analysis (what is right, wrong, or missing vs word limit)\n3. Total Written Marks Obtained."
                            )
                        try:
                            written_eval = call_gemini_multi(eval_prompt, uploaded_sheets)
                        except Exception as e:
                            written_eval = f"Evaluation error: {e}"

                mcq_total = len(t.get("mcqs", []))
                score_text = f"MCQs: {mcq_correct}/{mcq_total}" if mcq_total else "Evaluated"
                summary_md = f"**MCQs:** {mcq_correct}/{mcq_total}\n\n{written_eval}" if mcq_total else written_eval

                st.session_state["result_ready_ts"] = time.time() + 300
                st.session_state["test_result"] = {
                    "topic": t["topic"],
                    "diff": t["diff"],
                    "mcq_correct": mcq_correct,
                    "mcq_total": mcq_total,
                    "mcq_results": mcq_results,
                    "written_eval": written_eval,
                    "score_text": score_text,
                }
                st.session_state["my_tests"].append({
                    "topic": t["topic"],
                    "diff": t["diff"],
                    "score_text": score_text,
                    "date": time.strftime("%d %b %Y, %I:%M %p"),
                    "summary": summary_md,
                })
                st.session_state["active_test"] = None
                st.session_state["test_end_ts"] = None
                st.rerun()

    elif st.session_state["test_result"] is not None:
        res = st.session_state["test_result"]
        st.subheader(f"📊 Result: {res['topic']} ({res['diff']})")

        if st.session_state.get("result_ready_ts"):
            st.info("⏳ **Your result will be out within 5 mins!** Analysis is shown below:")
            live_countdown_html(st.session_state["result_ready_ts"], label_prefix="Result timer: ")

        if res["mcq_total"] > 0:
            st.metric("MCQ Score (1 mark each)", f"{res['mcq_correct']} / {res['mcq_total']}")
            for i, r in enumerate(res["mcq_results"], start=1):
                bg = "#DCFCE7" if r["is_ok"] else "#FEE2E2"
                fg = "#166534" if r["is_ok"] else "#991B1B"
                bd = "#86EFAC" if r["is_ok"] else "#FCA5A5"
                ic = "✅" if r["is_ok"] else "❌"
                st.markdown(
                    f'<div style="background:{bg};color:{fg};padding:12px 16px;border-radius:10px;margin-bottom:8px;border:1px solid {bd};">'
                    f'{ic} <b>Q{i}. {r["q"]}</b><br>Your answer: {r["picked"]} | Correct: <b>{r["correct"]}</b><br>'
                    f'<span style="font-size:0.92rem;">{r["explanation"]}</span></div>',
                    unsafe_allow_html=True,
                )

        if res.get("written_eval"):
            with st.container(border=True):
                st.markdown("### 📝 Written Answer Evaluation & Mistake Analysis")
                st.markdown(res["written_eval"])

        if st.button(tr("test_new_btn"), type="primary"):
            st.session_state["test_result"] = None
            st.session_state["result_ready_ts"] = None
            st.rerun()
