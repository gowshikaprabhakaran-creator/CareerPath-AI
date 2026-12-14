# CareerPath-AI
AI-Assisted Education and Career Intelligence Platform
# CareerPath AI — Flask Career Guidance Prototype

A responsive Flask application for the SVC AIML Buildathon 2026. This project is an educational prototype: it combines curated career guidance, transparent skill-overlap matching, a rule-based learning roadmap, keyword-based resume feedback, and a Random Forest student-score estimate trained on synthetic demo records.

## Features
- **Career recommendations:** choose a study area and interest to receive curated role suggestions.
- **Skill-gap analysis:** compare selected skills with six example role profiles. Match percentage = matched required skills / profile skills; it is not a hiring probability.
- **Learning roadmap:** six-step, role-specific learning sequences.
- **Resume analysis:** upload PDF/TXT (2 MB max) or paste text. PDF extraction uses `pypdf`; skill detection and section checks are keyword/rule based.
- **Student performance estimate:** scikit-learn `RandomForestRegressor` trained on the included synthetic CSV. A transparent weighted fallback is used only if ML libraries/data are unavailable.
- **Responsive frontend**, JSON APIs and automated Flask tests.

## Important limitations and responsible use
`data/performance_demo_dataset.csv` is **synthetic demonstration data**, not real student records. It is included only to demonstrate a reproducible ML pipeline. No validation against a representative real-world cohort has been performed, so no accuracy, fairness or predictive-validity claim is made. Do not use its output for grading, admissions, scholarships, interventions or other high-stakes decisions. Career matching is profile overlap, career guidance is curated mapping, roadmaps are authored templates, and resume analysis is keyword-based—not generative AI or a trained NLP model. The application does not connect to external AI APIs.

## Windows 10/11 + VS Code setup (beginner steps)
1. Download and extract `CareerPath_AI_Complete.zip` to a folder you can find (for example, `Documents`).
2. Open **VS Code** → **File → Open Folder...** → select the extracted `CareerPath_AI_Complete` folder.
3. Select **Terminal → New Terminal**. Confirm the terminal is in the project folder (the path should end in `CareerPath_AI_Complete`).
4. Check Python: `py --version`. Use Python 3.10–3.13. If `py` is not found, install Python from the official Python website and enable **Add Python to PATH**, then restart VS Code.
5. Create a virtual environment: `py -m venv .venv`
6. Activate it in PowerShell: `.venv\Scripts\Activate.ps1`. If PowerShell blocks activation, use the VS Code terminal dropdown to choose **Command Prompt**, then run `.venv\Scripts\activate.bat`.
7. Install packages: `python -m pip install --upgrade pip` then `python -m pip install -r requirements.txt`.
8. Run automated tests: `python -m unittest discover -s tests -v`.
9. Start the website: `python app.py`.
10. Open `http://127.0.0.1:5000` in your browser. Keep the terminal open while using the site. Press `Ctrl+C` in the terminal to stop it.

If `python` is not recognized but the launcher works, replace `python` with `py` in steps 7–9. If package installation fails, check internet connectivity and that the virtual environment is active.

## API reference
All request/response bodies are JSON except resume multipart form upload.

| Method | Endpoint | Input | Purpose |
|---|---|---|---|
| GET | `/` | — | Frontend |
| GET | `/api/health` | — | Health check |
| POST | `/api/guidance` | `interest`, `education`, `goal` | Curated role suggestions |
| POST | `/api/recommend` | `skills: string[]` | Skill overlap and missing skills |
| POST | `/api/roadmap` | `career` | Learning milestones |
| POST | `/api/resume` | multipart `resume_file` or `resume_text` | Resume keyword review |
| POST | `/api/performance` | `attendance`, `assignment`, `internal_exam`, `study_hours` | Demo regression estimate |

## Project structure
```
CareerPath_AI_Complete/
├── app.py
├── requirements.txt
├── README.md
├── data/performance_demo_dataset.csv
├── docs/BUILDATHON_DOCUMENTATION.md
├── tests/test_app.py
├── templates/index.html
└── static/css/style.css, js/app.js
```

## Dataset
The CSV contains numeric demonstration features (`attendance`, `assignment`, `internal_exam`, `study_hours`) and target (`outcome_score`). The values are synthetic, with no real-person identifiers or provenance from a school. See `docs/BUILDATHON_DOCUMENTATION.md` for the dataset disclosure.

## Troubleshooting
- **`ModuleNotFoundError: flask`**: activate `.venv`, then run `python -m pip install -r requirements.txt`.
- **PDF upload says unreadable**: use a text-based PDF (not a scanned image-only PDF) or paste the resume text.
- **Port 5000 is busy**: close the other local Flask process, or change the port in the final `app.run` line of `app.py` (for example, `port=5001`) and visit that port.
- **No PDF extraction from scanned files**: OCR is not included.

## Before deployment
Use a production WSGI server, HTTPS, appropriate privacy/consent and retention policies, malware scanning, stricter operational monitoring, and validated representative datasets. This development server is for local demonstration only.
