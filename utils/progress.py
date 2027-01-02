"""Progress graph: how the scores of this visit are changing, test by test and subject by subject."""
from html import escape

import streamlit as st

from utils.style import theme_colors


def scores_of(record: dict) -> dict:
    """{subject: [marks got, total marks]} of one checked test."""
    scores = {}

    def add(subject, got, total):
        row = scores.setdefault(subject or record["topic"], [0.0, 0.0])
        row[0] += got
        row[1] += total

    for q in record["mcq"]:
        picked, right = q["picked"], False
        if picked is not None:
            right = (abs(picked - q["answer"]) <= max(0.01, abs(q["answer"]) * 0.005) if not q["options"]
                     else picked == q["answer"])
        cut = 0 if picked is None or right else record.get("neg", 0) * q["marks"]
        add(q["section"], q["marks"] if right else -cut, q["marks"])
    if not record["error"]:  # written answers count only after checking
        written = record["written"]
        for i, row in enumerate(record["review"]):
            subject = written[i]["section"] if i < len(written) else ""
            add(subject, row["got"], row["max"])
    return scores


def bar(label: str, got: float, total: float, colors: dict) -> str:
    percent = max(0.0, min(100.0, got / total * 100))
    colour = "#16A34A" if percent >= 60 else "#D97706" if percent >= 35 else "#DC2626"
    return (
        f'<div style="margin:8px 0;color:{colors["TEXT_MAIN"]};">'
        f'<div style="display:flex;justify-content:space-between;gap:12px;font-size:0.92rem;">'
        f'<span>{escape(label)}</span><b>{percent:.0f}%</b></div>'
        f'<div style="background:{colors["BORDER"]};border-radius:8px;height:14px;">'
        f'<div style="width:{percent:.1f}%;background:{colour};border-radius:8px;height:14px;"></div></div></div>'
    )


def show_progress(records: list):
    st.subheader("📈 Progress Graph")
    st.caption("Page refresh ya band karne par ye graph mit jaata hai.")
    colors = theme_colors()
    tests, subjects = [], {}
    for number, record in enumerate(records, 1):
        scores = scores_of(record)
        got = sum(s[0] for s in scores.values())
        total = sum(s[1] for s in scores.values())
        if not total:
            continue
        tests.append((f"Test {number}: {record['topic']}", got, total))
        for subject, (marks, out_of) in scores.items():
            row = subjects.setdefault(subject, [0.0, 0.0])
            row[0] += marks
            row[1] += out_of
    if not tests:
        st.info("Test submit karne ke baad yahan graph dikhega.")
        return

    st.markdown("**Har test ka score**")
    st.markdown("".join(bar(*test, colors) for test in tests), unsafe_allow_html=True)
    st.markdown("**Subject / topic ke hisab se**")
    weakest_first = sorted(subjects.items(), key=lambda item: item[1][0] / item[1][1])
    st.markdown("".join(bar(name, got, total, colors) for name, (got, total) in weakest_first),
                unsafe_allow_html=True)
