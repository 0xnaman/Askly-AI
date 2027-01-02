"""Exam patterns for the My Tests page.

A pattern is: writing minutes, negative marking and a list of sections.
A section is (subject, question type, number of questions, marks for each question).
Types: mcq, ar (assertion-reason), num (numerical), case (case study), written.
"neg" is the part of a question's marks cut for a wrong objective answer.

Patterns change every year, so check the latest official notice now and then.
"""

OBJECTIVE = ("mcq", "ar", "num")

SCHOOL = [f"Class {i}" for i in range(1, 13)]
JOB = "Job Preparation"

TYPE_NAMES = {"mcq": "MCQ", "ar": "Assertion-Reason", "num": "Numerical", "case": "Case Study",
              "written": "Written"}


def _p(minutes, sections, neg=0.0, note=""):
    return {"minutes": minutes, "neg": neg, "note": note, "sections": sections}


def _paper(subject, mcq=0, ar=0, case=0, m2=0, m3=0, m4=0, m5=0, m7=0, m10=0):
    """Sections of a normal school or college paper."""
    rows = [(subject, "mcq", mcq, 1), (subject, "ar", ar, 1)]
    rows += [(subject, "written", n, marks) for marks, n in ((2, m2), (3, m3), (4, m4), (5, m5), (7, m7), (10, m10))]
    rows.append((subject, "case", case, 4))
    return [row for row in rows if row[2]]


def _mcq(marks, *parts):
    return [(subject, "mcq", count, marks) for subject, count in parts]


# ---------------------------------------------------------------- school
def _school(number: int) -> dict:
    if number <= 5:
        note = "Is class ka koi national pattern nahi hai, ye practice paper hai."
        return {s: _p(60, _paper(s, mcq=10, case=1, m2=5, m3=2), note=note)
                for s in ("Maths", "EVS / Science", "English", "Hindi")}
    if number <= 8:
        note = "Class 6-8 ka paper school ke hisab se hota hai, ye practice pattern hai."
        return {s: _p(120, _paper(s, mcq=10, ar=2, case=2, m2=5, m3=4, m5=2), note=note)
                for s in ("Maths", "Science", "Social Science", "English", "Hindi")}
    maths = _paper("Maths", mcq=18, ar=2, m2=5, m3=6, m5=4, case=3)
    science = _paper("Science", mcq=16, ar=4, m2=6, m3=7, m5=3, case=3)
    if number <= 10:
        return {
            "Science": _p(180, science),
            "Maths": _p(180, maths),
            "Social Science": _p(180, _paper("Social Science", mcq=20, m2=4, m3=5, m5=5, case=3)),
            "English": _p(180, _paper("English", mcq=20, m2=6, m3=6, m5=6)),
            "Hindi": _p(180, _paper("Hindi", mcq=20, m2=10, m5=4, m10=2)),
        }
    patterns = {s: _p(180, _paper(s, mcq=12, ar=4, m2=5, m3=7, m5=3, case=2))
                for s in ("Physics", "Chemistry", "Biology")}
    patterns["Maths"] = _p(180, _paper("Maths", mcq=18, ar=2, m2=5, m3=6, m5=4, case=3))
    for s in ("Accountancy", "Business Studies", "Economics", "History", "Political Science", "English"):
        patterns[s] = _p(180, _paper(s, mcq=20, m3=8, m4=4, m5=4))
    return patterns


# ---------------------------------------------------------------- jobs (all objective)
JOB_PATTERNS = {
    "SSC CGL Tier-1": _p(60, _mcq(2, ("Reasoning", 25), ("General Awareness", 25),
                                  ("Quantitative Aptitude", 25), ("English", 25)), neg=0.25),
    "SSC GD Constable": _p(60, _mcq(2, ("Reasoning", 20), ("GK & Awareness", 20),
                                    ("Elementary Maths", 20), ("English / Hindi", 20)), neg=0.125),
    "Bank PO (IBPS Prelims)": _p(60, [("English", "mcq", 30, 1), ("Quantitative Aptitude", "mcq", 35, 30 / 35),
                                      ("Reasoning", "mcq", 35, 40 / 35)], neg=0.25),
    "Railway NTPC (CBT 1)": _p(90, _mcq(1, ("General Awareness", 40), ("Mathematics", 30),
                                        ("Reasoning", 30)), neg=1 / 3),
    "UP Police Constable": _p(120, _mcq(2, ("General Knowledge", 38), ("General Hindi", 37),
                                        ("Numerical Ability", 38), ("Reasoning", 37)), neg=0.25,
                              note="Subject-wise question aur negative marking latest notification se confirm karein."),
    "CTET Paper 1 (Class 1-5)": _p(150, _mcq(1, ("Child Development", 30), ("Language 1", 30),
                                             ("Language 2", 30), ("Maths", 30), ("EVS", 30))),
    "CTET Paper 2 (Class 6-8)": _p(150, _mcq(1, ("Child Development", 30), ("Language 1", 30),
                                             ("Language 2", 30), ("Maths & Science / SST", 60))),
    "UPSC Prelims GS-1": _p(120, _mcq(2, ("General Studies", 100)), neg=1 / 3),
}


# ---------------------------------------------------------------- other courses
def _course(level: str) -> dict:
    college = "Har university ka pattern alag hota hai, apne college ke paper se mila lein."
    if level == "NEET":
        return {"NEET (UG)": _p(180, _mcq(4, ("Physics", 45), ("Chemistry", 45), ("Biology", 90)), neg=0.25)}
    if level == "JEE":
        sections = []
        for subject in ("Physics", "Chemistry", "Mathematics"):
            sections += [(subject, "mcq", 20, 4), (subject, "num", 5, 4)]
        return {"JEE Main": _p(180, sections, neg=0.25)}
    if level == "B.Tech":
        return {"Semester paper (70 marks)": _p(180, _paper("", m2=7, m7=8), note=college)}
    if level == "BCA":
        return {"MCQ paper": _p(60, _paper("", mcq=40), note="Questions aur timer apne paper ke hisab se badal lein."),
                "Semester paper (70 marks)": _p(180, _paper("", m2=10, m10=5), note=college),
                "Internal test (30 marks)": _p(60, _paper("", mcq=10, m2=5, m5=2), note=college)}
    if level == "Degree":
        return {"Semester paper (70 marks)": _p(180, _paper("", m2=5, m5=4, m10=4), note=college)}
    return {}


def patterns_for(level: str) -> dict:
    """Ready patterns for a class, course or for job exams."""
    if level in SCHOOL:
        return _school(int(level.split()[1]))
    if level == JOB:
        return JOB_PATTERNS
    return _course(level)


def scaled(sections: list, part: float) -> list:
    """A smaller mock with the same mix of sections."""
    return [(s, t, max(1, round(n * part)), m) for s, t, n, m in sections]


def total_marks(sections: list) -> float:
    return round(sum(n * m for _, _, n, m in sections), 2)


def from_search(data: dict) -> dict:
    """Turn the pattern found on Google into our format. Bad rows are dropped."""
    sections = []
    for row in data.get("sections", [])[:12]:
        try:
            kind = str(row.get("type", "mcq")).lower()
            kind = kind if kind in TYPE_NAMES else "mcq"
            count, marks = int(row["questions"]), float(row["marks_each"])
            if kind == "written":
                marks = min((2, 3, 4, 5, 7, 10), key=lambda m: abs(m - marks))
            elif kind == "case":
                marks = 4
            if 0 < count <= 200 and 0 < marks <= 20:
                sections.append((str(row.get("subject", ""))[:40], kind, count, marks))
        except (AttributeError, KeyError, TypeError, ValueError):
            continue
    if not sections or sum(s[2] for s in sections) > 300:
        return {}
    try:
        minutes = min(max(int(data.get("minutes", 60)), 5), 360)
        neg = min(max(float(data.get("negative_fraction", 0)), 0.0), 1.0)
    except (TypeError, ValueError):
        minutes, neg = 60, 0.0
    return _p(minutes, sections, neg=neg, note="Ye pattern web search se aaya hai, official notice se confirm karein.")
