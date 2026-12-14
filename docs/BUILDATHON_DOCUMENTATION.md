# CareerPath AI — Buildathon Documentation Draft

> Documentation is based on the included source code and bundled files. Replace bracketed screenshot placeholders only after capturing genuine screenshots from a running application. Do not describe the synthetic model as validated.

## 1. Project Overview
CareerPath AI is a Flask-based student career exploration prototype. It combines interest-based career suggestions, skill-profile overlap, curated learning roadmaps, keyword-based resume feedback, and an experimental student-performance regression estimate in one responsive web interface.

## 2. Problem Statement
Students may find it difficult to connect their interests and current skills to possible career directions, identify skills to develop, organize learning steps, and review how clearly their resume communicates relevant experience. This prototype explores a single, accessible workflow for these activities. It does not claim to solve labor-market matching or academic prediction reliably.

## 3. Proposed Solution
The application offers five tools: (1) curated career guidance based on study area and interest; (2) role matching based on overlap between user-selected skills and predefined skill profiles; (3) role-specific learning milestones; (4) PDF/TXT or pasted-text resume keyword review; and (5) an indicative score estimate from a Random Forest model trained on synthetic demonstration data. The UI communicates the limits of the match score and performance estimate.

## 4. System Architecture
**Browser UI (HTML/CSS/JavaScript)** → `fetch()` JSON/multipart requests → **Flask routes in `app.py`** → curated in-memory career profiles / keyword rules / CSV-loaded scikit-learn model → JSON response → rendered results in browser. Resume uploads are read in memory and are not stored by the application. The performance model is fitted from `data/performance_demo_dataset.csv` when a request is processed. No database, authentication, external AI API, or third-party API integration is implemented.

## 5. Technologies and Tools Used
- Python and Flask for HTTP routes and server-side logic.
- HTML5, CSS3 and vanilla JavaScript for the responsive interface.
- pandas for CSV loading; scikit-learn `RandomForestRegressor` for the demonstration regression model.
- pypdf for text extraction from text-based PDF files.
- Python `unittest` and Flask test client for automated endpoint tests.
- Visual Studio Code and Python virtual environments for local development.

## 6. Implementation Methodology
1. Define six curated career profiles with skill lists, descriptions and learning milestones.
2. Implement guidance mapping from the selected interest to one or more roles.
3. Compute skill-overlap percentages and missing-skill lists from role profiles.
4. Return curated learning steps for a selected role.
5. Extract PDF/TXT or pasted resume text; apply skill keyword and section-presence checks; return suggestions.
6. Load synthetic tabular data and fit a Random Forest regressor for the student estimate; constrain accepted input ranges and disclose limitations.
7. Connect each frontend form to its Flask API route and cover key routes with automated tests.

## 7. AI/ML Model Details
- **Student estimate:** scikit-learn `RandomForestRegressor(n_estimators=120, random_state=42, max_depth=8)`; input columns are attendance, assignment, internal exam and study hours; target is `outcome_score`.
- **Training data:** synthetic demonstration records bundled in the repository. The model is trained from the CSV during prediction calls; it is not a persisted model artifact.
- **No validation claim:** no held-out evaluation, external validation, calibration, subgroup/fairness analysis or predictive validity study is included. A numeric output is an experimental demonstration only—not a trustworthy prediction.
- **Career recommendations:** deterministic skill-overlap ranking against six hand-authored profiles, not a trained classifier.
- **Resume analyzer:** regular-expression keyword matching and section checks, not an NLP/LLM model.
- **Career guidance and roadmaps:** curated mappings and authored templates.

## 8. Dataset Information
`data/performance_demo_dataset.csv` includes four numeric features and one numeric target. The bundled records are synthetic examples created for this project demonstration; they are not sourced from real students, an institution or a public benchmark. There are no student identifiers. The dataset is not representative evidence and should not be used to infer real academic outcomes. Any future replacement should be collected with appropriate consent, de-identification, governance, documented provenance, representative sampling and evaluation.

## 9. API Integrations
No external API integration is present. Internal Flask endpoints are: `GET /api/health`; `POST /api/guidance`; `POST /api/recommend`; `POST /api/roadmap`; `POST /api/resume`; and `POST /api/performance`. Payload details and formats are documented in the root README.

## 10. Screenshots
**Do not fabricate screenshots.** Capture these from your own running build and insert the actual images before submission:
- `[Insert genuine screenshot: homepage and responsive navigation]`
- `[Insert genuine screenshot: career guidance results]`
- `[Insert genuine screenshot: skill matches and skill gaps]`
- `[Insert genuine screenshot: learning roadmap]`
- `[Insert genuine screenshot: resume analyzer results]`
- `[Insert genuine screenshot: student estimate and synthetic-data warning]`

Suggested process: run `python app.py`, open the local site in a browser, enter demo inputs, use Windows Snipping Tool (`Win + Shift + S`), and save the captured images in a new `docs/screenshots/` folder. Use only screenshots actually captured from the application.

## 11. Challenges Faced
**Suggested topics to confirm/edit based on your actual development experience:** keeping frontend request payloads consistent with Flask routes; handling PDF extraction differences between text PDFs and scanned documents; explaining skill overlap without implying job probability; and making the limitations of synthetic student data visible. Do not present these as personal experiences unless they reflect your work.

## 12. Future Enhancements
- Evaluate with a consented, representative and appropriately governed real dataset before considering any academic prediction use.
- Add train/test evaluation, error metrics, confidence/uncertainty communication, bias analysis and model monitoring.
- Expand career profiles using reviewed occupational frameworks and current labor-market evidence.
- Add semantic resume parsing, explainable feedback and OCR as optional, separately evaluated components.
- Add user accounts, saved roadmaps, progress tracking and database persistence with privacy controls.
- Add accessibility testing, localization, deployment hardening and a production WSGI deployment.
