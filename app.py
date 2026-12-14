from flask import Flask, render_template, request, jsonify
from pathlib import Path
import re
import math

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024
BASE_DIR = Path(__file__).resolve().parent


# ---------------- CAREER DATABASE ----------------

CAREERS = {
    "VLSI Design Engineer": {
        "skills": [
            "Digital Electronics", "Verilog", "RTL Design",
            "SystemVerilog", "Timing Analysis"
        ],
        "description": "Design and verify digital hardware used in semiconductor chips.",
        "roadmap": [
            "Strengthen digital electronics fundamentals",
            "Learn Verilog HDL",
            "Practise RTL design and testbenches",
            "Learn SystemVerilog and verification",
            "Understand synthesis and timing analysis",
            "Build and document a small RTL project"
        ]
    },

    "Embedded Systems Engineer": {
        "skills": [
            "C Programming", "Microcontrollers", "Arduino",
            "Embedded C", "Communication Protocols"
        ],
        "description": "Build software and hardware systems for devices, sensors and connected products.",
        "roadmap": [
            "Learn C programming",
            "Understand microcontrollers",
            "Practise GPIO, timers and interrupts",
            "Learn UART, SPI and I2C",
            "Explore RTOS fundamentals",
            "Build an embedded application"
        ]
    },

    "Software Developer": {
        "skills": [
            "Python", "Java", "Data Structures",
            "SQL", "Problem Solving"
        ],
        "description": "Create applications, services and software products.",
        "roadmap": [
            "Choose Python or Java",
            "Practise programming fundamentals",
            "Learn data structures and algorithms",
            "Learn databases and SQL",
            "Build APIs or web applications",
            "Publish two portfolio projects"
        ]
    },

    "AI / Machine Learning Engineer": {
        "skills": [
            "Python", "Statistics", "Machine Learning",
            "Data Analysis", "Deep Learning"
        ],
        "description": "Develop data-driven systems that learn patterns and support intelligent applications.",
        "roadmap": [
            "Learn Python",
            "Study statistics and linear algebra",
            "Practise data cleaning and visualisation",
            "Learn supervised and unsupervised ML",
            "Explore neural networks",
            "Build and evaluate an ML project"
        ]
    },

    "Data Analyst": {
        "skills": [
            "Excel", "SQL", "Python",
            "Statistics", "Data Visualization"
        ],
        "description": "Turn raw data into useful insights through analysis and reporting.",
        "roadmap": [
            "Learn spreadsheets and data cleaning",
            "Learn SQL",
            "Study descriptive statistics",
            "Practise Python or R for analysis",
            "Create dashboards",
            "Build a portfolio of analytical case studies"
        ]
    },

    "Cybersecurity Analyst": {
        "skills": [
            "Networking", "Linux", "Cybersecurity",
            "Python", "Risk Analysis"
        ],
        "description": "Help organisations identify, monitor and reduce information-security risks.",
        "roadmap": [
            "Understand computer networks",
            "Learn Linux fundamentals",
            "Study security principles",
            "Practise log analysis in safe labs",
            "Learn incident-response concepts",
            "Document defensive security projects"
        ]
    }
}


# ---------------- SKILL DATABASE ----------------

SKILL_KEYWORDS = sorted(
    {skill for career in CAREERS.values() for skill in career["skills"]}
    | {
        "Leadership",
        "Communication",
        "Teamwork",
        "HTML",
        "CSS",
        "JavaScript",
        "Git",
        "MATLAB",
        "LTspice"
    }
)


# ---------------- CAREER MATCHING ----------------

def career_matches(selected):

    selected_norm = {skill.lower() for skill in selected}

    results = []

    for name, item in CAREERS.items():

        required = item["skills"]

        matched = [
            skill for skill in required
            if skill.lower() in selected_norm
        ]

        missing = [
            skill for skill in required
            if skill.lower() not in selected_norm
        ]

        score = round(
            100 * len(matched) / len(required)
        )

        results.append({
            "career": name,
            "score": score,
            "matched": matched,
            "missing": missing,
            "description": item["description"]
        })

    return sorted(
        results,
        key=lambda item: item["score"],
        reverse=True
    )


# ---------------- RESUME TEXT EXTRACTION ----------------

def read_resume_text(upload):

    filename = (upload.filename or "").lower()

    if filename.endswith(".txt"):

        return upload.read().decode(
            "utf-8",
            errors="ignore"
        )

    elif filename.endswith(".pdf"):

        try:

            from pypdf import PdfReader
            import io

            reader = PdfReader(
                io.BytesIO(upload.read())
            )

            return "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        except ImportError:

            raise ValueError(
                "PDF reading requires pypdf. Run: python -m pip install pypdf"
            )

        except Exception:

            raise ValueError(
                "Unable to read this PDF. Try a text-based PDF."
            )

    else:

        raise ValueError(
            "Please upload a PDF or TXT file."
        )


# ---------------- STUDENT PERFORMANCE ----------------

def performance_prediction(values):

    """
    Python-based weighted estimate.

    Does not require:
    - scikit-learn
    - NumPy
    - SciPy

    This is a prototype estimate, not an ML prediction.
    """

    attendance = values["attendance"]
    assignment = values["assignment"]
    internal_exam = values["internal_exam"]
    study_hours = values["study_hours"]

    estimate = (
        attendance * 0.20
        + assignment * 0.25
        + internal_exam * 0.40
        + (study_hours / 12 * 100) * 0.15
    )

    estimate = max(
        0.0,
        min(100.0, estimate)
    )

    return (
        estimate,
        "Python-based Weighted Estimate (No ML dependencies required)"
    )


# ---------------- HEALTH API ----------------

@app.get("/api/health")
def health():

    return jsonify({
        "status": "ok",
        "service": "CareerPath AI"
    })


# ---------------- HOME PAGE ----------------

@app.route("/")
def home():

    return render_template(
        "index.html",
        careers=CAREERS,
        skills=SKILL_KEYWORDS
    )


# ---------------- CAREER GUIDANCE ----------------

@app.post("/api/guidance")
def guidance():

    data = request.get_json(silent=True) or {}

    interest = str(data.get("interest", ""))

    goal = data.get("goal", "")

    mapping = {

        "VLSI & Semiconductors": [
            "VLSI Design Engineer"
        ],

        "Embedded & IoT": [
            "Embedded Systems Engineer"
        ],

        "Software Development": [
            "Software Developer"
        ],

        "AI & Machine Learning": [
            "AI / Machine Learning Engineer"
        ],

        "Data & Analytics": [
            "Data Analyst",
            "AI / Machine Learning Engineer"
        ],

        "Cybersecurity": [
            "Cybersecurity Analyst"
        ]
    }

    names = mapping.get(
        interest,
        list(CAREERS.keys())[:3]
    )

    recommendations = []

    for name in names:

        recommendations.append({
            "name": name,
            "description": CAREERS[name]["description"]
        })

    return jsonify({

        "education": data.get("education", ""),
        "goal": goal,
        "interest": interest,
        "recommendations": recommendations

    })


# ---------------- CAREER RECOMMENDATION ----------------

@app.post("/api/recommend")
def recommend():

    data = request.get_json(silent=True) or {}

    selected = data.get("skills", [])

    if not isinstance(selected, list) or not selected:

        return jsonify({
            "error": "Select at least one skill."
        }), 400

    selected = [
        skill for skill in selected
        if isinstance(skill, str)
        and skill in SKILL_KEYWORDS
    ]

    if not selected:

        return jsonify({
            "error": "Choose skills from the provided skill list."
        }), 400

    return jsonify({
        "results": career_matches(selected)
    })


# ---------------- LEARNING ROADMAP ----------------

@app.post("/api/roadmap")
def roadmap():

    data = request.get_json(silent=True) or {}

    career = data.get("career")

    if career not in CAREERS:

        return jsonify({
            "error": "Please select a valid career."
        }), 400

    return jsonify({

        "career": career,
        "steps": CAREERS[career]["roadmap"]

    })


# ---------------- RESUME ANALYZER ----------------

@app.post("/api/resume")
def resume():

    text = request.form.get(
        "resume_text",
        ""
    ).strip()

    upload = request.files.get("resume_file")

    if upload and upload.filename:

        try:

            text = read_resume_text(upload)

        except ValueError as exc:

            return jsonify({
                "error": str(exc)
            }), 400

    if not text:

        return jsonify({
            "error": "Upload a PDF/TXT resume or paste resume text."
        }), 400

    found = []

    for skill in SKILL_KEYWORDS:

        pattern = (
            r"(?<![A-Za-z0-9])"
            + re.escape(skill)
            + r"(?![A-Za-z0-9])"
        )

        if re.search(pattern, text, re.I):

            found.append(skill)

    suggestions = []

    if not found:

        suggestions.append(
            "Add a clearly labelled technical skills section if relevant."
        )

    if not re.search(
        r"\b(project|projects)\b",
        text,
        re.I
    ):

        suggestions.append(
            "Add academic or personal projects."
        )

    if not re.search(
        r"\b(internship|experience|work experience)\b",
        text,
        re.I
    ):

        suggestions.append(
            "Include internships, volunteering or practical experience where applicable."
        )

    if not re.search(
        r"\b(education|degree|university|college)\b",
        text,
        re.I
    ):

        suggestions.append(
            "Make your education details easy to find."
        )

    suggestions.append(
        "Use measurable outcomes where possible and proofread before applying."
    )

    return jsonify({

        "skills": found,

        "character_count": len(text),

        "suggestions": suggestions,

        "notice": (
            "Keyword-based prototype review. "
            "It does not guarantee hiring outcomes."
        )

    })


# ---------------- STUDENT PERFORMANCE API ----------------

@app.post("/api/performance")
def performance():

    data = request.get_json(silent=True) or {}

    try:

        values = {

            "attendance": float(data["attendance"]),

            "assignment": float(data["assignment"]),

            "internal_exam": float(data["internal_exam"]),

            "study_hours": float(data["study_hours"])

        }

        if not all(
            math.isfinite(value)
            for value in values.values()
        ):

            raise ValueError()

        if not (
            0 <= values["attendance"] <= 100
            and 0 <= values["assignment"] <= 100
            and 0 <= values["internal_exam"] <= 100
            and 0 <= values["study_hours"] <= 12
        ):

            raise ValueError()

    except (KeyError, ValueError, TypeError):

        return jsonify({

            "error": "Enter valid values within the displayed ranges."

        }), 400

    score, method = performance_prediction(values)

    if score >= 80:

        message = (
            "Strong indicators. Keep your learning routine consistent."
        )

    elif score >= 60:

        message = (
            "A promising foundation. Focus on the lowest-scoring areas."
        )

    else:

        message = (
            "Consider a steady study plan and seek support in challenging topics."
        )

    return jsonify({

        "score": round(score, 1),

        "message": message,

        "method": method,

        "notice": (
            "Prototype estimate only. "
            "This weighted estimate is not a validated academic prediction."
        )

    })


# ---------------- APPLICATION START ----------------

if __name__ == "__main__":

    app.run(
        debug=False,
        host="127.0.0.1",
        port=5000
    )