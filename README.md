<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F4C81,100:00A8A8&height=200&section=header&text=Medi-Predictor&fontSize=42&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Real-Time%20Multi-Disease%20Prediction%20Dashboard&descAlignY=55&descSize=18" width="100%" />

<img src="https://readme-typing-svg.demolab.com/?font=Fira+Code&size=20&pause=1000&color=00A8A8&center=true&vCenter=true&width=650&lines=Diabetes+%C2%B7+Heart+Disease+%C2%B7+Parkinson's+screening;Secure+login+%2B+per-user+prediction+history;YAML-driven+%E2%80%94+zero+hardcoded+model+paths;Symptom+triage+%2B+CSV%2FJSON+report+export" alt="Typing SVG" />

<br/>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![scikit--learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![YAML](https://img.shields.io/badge/Config-YAML-CB171E?style=for-the-badge&logo=yaml&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

🩺

</div>

<br/>

> ⚠️ **Important disclaimer:** this project is for educational, research, and prototype-level screening support only. It is **not** a medical diagnosis system and must not replace consultation with qualified healthcare professionals.

<br/>

## 📑 Table of contents

- [Overview](#-overview)
- [What the project does](#-what-the-project-does)
- [Key features](#-key-features)
- [Tech stack](#-tech-stack)
- [System architecture](#-system-architecture)
- [Project structure](#-project-structure)
- [Machine learning modules](#-machine-learning-modules)
- [No-hardcoding approach](#-no-hardcoding-approach)
- [Installation & setup](#-installation--setup)
- [Configuration files](#-configuration-files)
- [Usage guide](#-usage-guide)
- [Prediction reports & history](#-prediction-reports--history)
- [Future enhancements](#-future-enhancements)
- [Resume description](#-resume-description)

<br/>

---

## 🔭 Overview

**Medi-Predictor** is a real-time multi-disease prediction dashboard built with **Python**, **Streamlit**, and **Machine Learning**. Users securely log in, enter clinical or biomedical parameters, run disease risk predictions, check symptoms, and export reports — all from one dashboard.

<div align="center">

| Module | Predicts |
|---|---|
| 🍬 Diabetes | Risk based on clinical features (glucose, BMI, insulin, etc.) |
| ❤️ Heart Disease | Cardiovascular risk from medical & demographic parameters |
| 🧠 Parkinson's Disease | Risk from biomedical voice measurements |
| 🩹 Symptom Checker | Triage-style guidance based on selected symptoms |

</div>

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## ⚙️ What the project does

```text
User Login / Signup
        ↓
Select Prediction Module
        ↓
Enter Patient / Clinical / Voice Biomarker Inputs
        ↓
Load Relevant ML Model Dynamically
        ↓
Generate Disease Risk Prediction
        ↓
Save History + Export CSV/JSON Report
```

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## ⭐ Key features

<table>
<tr><td>🔐</td><td><b>Authentication</b> — signup, login, SHA-256 password hashing, per-user prediction history</td></tr>
<tr><td>🩺</td><td><b>Disease prediction</b> — Diabetes, Heart Disease, Parkinson's, with dynamic model loading</td></tr>
<tr><td>🚑</td><td><b>Symptom checker</b> — condition matching, severity-based triage, emergency guidance, YAML-based rules</td></tr>
<tr><td>📊</td><td><b>Dashboard</b> — clean Streamlit UI, sidebar navigation, real-time result display</td></tr>
<tr><td>📤</td><td><b>Reports</b> — prediction history storage, CSV/JSON export, downloadable reports</td></tr>
<tr><td>⚙️</td><td><b>Zero hardcoding</b> — model paths, feature definitions, and symptom rules all YAML-driven</td></tr>
</table>

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## 🧰 Tech stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Web Framework | Streamlit |
| Machine Learning | Scikit-learn |
| Data Handling | Pandas, NumPy |
| Model Storage | Pickle / `.sav` files |
| Configuration | YAML |
| Authentication | SHA-256 password hashing |
| Report Export | CSV, JSON |
| UI Theme | Streamlit theme config |
| Version Control | Git and GitHub |

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## 🏗 System architecture

```text
Medi-Predictor
│
├── Streamlit Frontend
│   ├── Login / Signup
│   ├── Dashboard
│   ├── Disease Prediction Forms
│   ├── Symptom Checker
│   └── History Viewer
│
├── Service Layer
│   ├── ModelService
│   └── SymptomService
│
├── Utility Layer
│   ├── Config Loader
│   ├── Security Helpers
│   └── Storage Helpers
│
├── Configuration Layer
│   ├── config.yaml
│   ├── features.yaml
│   └── symptoms.yaml
│
├── Model Layer
│   ├── diabetes_model.sav
│   ├── heart_disease_model.sav
│   └── parkinsons_model.sav
│
└── Runtime Data
    ├── Users
    ├── Prediction History
    └── Exported Reports
```

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## 🗂 Project structure

```text
Multiple-Disease-Prediction-App-main/
│
├── app.py
├── requirements.txt
├── .gitignore
├── .gitattributes
│
├── .streamlit/
│   └── config.toml
│
├── assets/
│   └── .gitkeep
│
├── data/
│   ├── users/.gitkeep
│   ├── history/.gitkeep
│   └── exports/.gitkeep
│
├── models/
│   ├── diabetes_model.sav
│   ├── heart_disease_model.sav
│   └── parkinsons_model.sav
│
├── services/
│   ├── model_service.py
│   └── symptom_service.py
│
├── utils/
│   ├── config.py
│   ├── security.py
│   └── storage.py
│
└── variables/
    ├── config.yaml
    ├── features.yaml
    └── symptoms.yaml
```

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## 🧬 Machine learning modules

<details open>
<summary><b>🍬 Diabetes Risk Prediction</b></summary>
<br>

Predicts diabetes risk from: Pregnancies, Glucose level, Blood pressure, Skin thickness, Insulin, BMI, Diabetes pedigree function, Age.

```text
models/diabetes_model.sav
```
</details>

<details>
<summary><b>❤️ Heart Disease Risk Prediction</b></summary>
<br>

Predicts cardiovascular risk from: Age, Sex, Chest pain type, Resting blood pressure, Cholesterol, Fasting blood sugar, Resting ECG, Maximum heart rate, Exercise-induced angina, ST depression, Slope, Major vessels, Thalassemia value.

```text
models/heart_disease_model.sav
```
</details>

<details>
<summary><b>🧠 Parkinson's Disease Risk Prediction</b></summary>
<br>

Predicts risk from biomedical voice measurements: MDVP:Fo, MDVP:Fhi, MDVP:Flo, Jitter, Shimmer, NHR, HNR, RPDE, DFA, Spread values, D2, PPE.

```text
models/parkinsons_model.sav
```
</details>

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## 🧩 No-hardcoding approach

This project avoids hardcoded model paths, form inputs, and symptom rules — everything lives in YAML.

<details>
<summary><b>Example <code>variables/config.yaml</code></b> (click to expand)</summary>

```yaml
MODELS:
  diabetes:
    display_name: "Diabetes Risk Prediction"
    path: "models/diabetes_model.sav"
    positive_label: 1
  heart:
    display_name: "Heart Disease Risk Prediction"
    path: "models/heart_disease_model.sav"
    positive_label: 1
  parkinsons:
    display_name: "Parkinson's Disease Risk Prediction"
    path: "models/parkinsons_model.sav"
    positive_label: 1
```
</details>

| File | Controls |
|---|---|
| `variables/config.yaml` | Model paths, display names, positive labels |
| `variables/features.yaml` | Form fields — labels, input types, min/max/default, tab grouping |
| `variables/symptoms.yaml` | Conditions, symptoms, severity levels, advice messages |

> New input fields or symptom rules can be added without ever touching `app.py`.

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## 🛠 Installation & setup

**1. Clone the repository**
```powershell
git clone https://github.com/Ishita0501/Medi-Predictor-real-time-multi-disease-prediction-dashboard.git
cd Medi-Predictor-real-time-multi-disease-prediction-dashboard
```

**2. Create a virtual environment**
```powershell
py -3.11 -m venv venv
```

**3. Install dependencies**
```powershell
.\venv\Scripts\python.exe -m pip install --upgrade pip setuptools wheel
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

**4. Run the app**
```powershell
.\venv\Scripts\python.exe -m streamlit run app.py --server.fileWatcherType none
```

Open 👉 `http://localhost:8501`

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## ⚙️ Configuration files

| File | Stores |
|---|---|
| `variables/config.yaml` | App name, page title, model paths, runtime folders, export settings |
| `variables/features.yaml` | Disease-specific input fields, labels, input type, min/max/default, tab grouping |
| `variables/symptoms.yaml` | Conditions, symptoms, severity levels, advice messages |
| `.streamlit/config.toml` | Streamlit theme, light mode, primary color, file watcher setting |

**Model files** the app expects:
```text
models/diabetes_model.sav
models/heart_disease_model.sav
models/parkinsons_model.sav
```
> To swap a model, drop the new `.sav` file into `models/` and update its path in `variables/config.yaml` — no code changes needed.

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## 🎮 Usage guide

<details open>
<summary><b>1️⃣ Create account & log in</b></summary>
<br>

Open the app → **Create Account** → enter full name, username, and password → log in.
</details>

<details>
<summary><b>2️⃣ Dashboard</b></summary>
<br>

Shows active disease models, total user predictions, project disclaimer, and navigation sidebar.
</details>

<details>
<summary><b>3️⃣ Diabetes / Heart Disease / Parkinson's prediction</b></summary>
<br>

Open the relevant module → enter clinical or biomedical values → click **Analyze** → view result and download the report.
</details>

<details>
<summary><b>4️⃣ Symptom checker</b></summary>
<br>

Open **Symptom Checker** → select symptoms → click **Analyze Symptoms** → view matched condition, severity, and recommended action.
</details>

<details>
<summary><b>5️⃣ Prediction history</b></summary>
<br>

Open **Prediction History** → view previous predictions → download full history as JSON.
</details>

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## 📦 Prediction reports & history

Runtime data is stored — and gitignored for privacy — inside:

```text
data/exports/     → generated reports
data/history/     → user prediction history
data/users/       → user login data
```

> Only `.gitkeep` placeholders are pushed to GitHub; real user/report data never leaves your machine.

<details>
<summary><b>Recommended <code>.gitignore</code></b> (click to expand)</summary>

```gitignore
# Python cache
__pycache__/
*.pyc
*.pyo
*.pyd
.ipynb_checkpoints/

# Virtual environments
venv/
.venv/
env/

# Streamlit secrets
.streamlit/secrets.toml

# Runtime user/private data
data/users/*
data/history/*
data/exports/*
!data/users/.gitkeep
!data/history/.gitkeep
!data/exports/.gitkeep

# Local generated files
folder_structure.txt

# OS/editor files
.DS_Store
Thumbs.db
.vscode/
.idea/

# Environment files
.env
```
</details>

<details>
<summary><b>GitHub push commands</b> (click to expand)</summary>

```powershell
git add .gitignore .gitattributes
git commit -m "chore: configure repository metadata and ignored runtime files"

git add README.md requirements.txt
git commit -m "docs: add project documentation and dependencies"

git add app.py
git commit -m "feat: add real-time multi-disease prediction dashboard"

git add services\
git commit -m "feat: add model and symptom prediction services"

git add utils\
git commit -m "feat: add config security and storage utilities"

git add variables\
git commit -m "config: add dynamic model feature and symptom configuration"

git add .streamlit\config.toml
git commit -m "style: add Streamlit dashboard theme configuration"

git add models\diabetes_model.sav models\heart_disease_model.sav models\parkinsons_model.sav
git commit -m "model: add trained disease prediction models"

git add assets\.gitkeep data\users\.gitkeep data\history\.gitkeep data\exports\.gitkeep
git commit -m "chore: add runtime folder placeholders"

git push -u origin main
```
</details>

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## 🚀 Future enhancements

- [ ] Admin dashboard
- [ ] Doctor review panel
- [ ] PDF medical report generation
- [ ] Email report delivery
- [ ] Cloud database integration
- [ ] OAuth login
- [ ] Role-based access control
- [ ] Explainable AI using SHAP/LIME
- [ ] Model performance dashboard
- [ ] API backend using FastAPI
- [ ] Docker deployment
- [ ] Streamlit Cloud deployment
- [ ] Emergency helpline integration
- [ ] Multi-language support

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

## 💼 Resume description

> Built Medi-Predictor, a real-time multi-disease prediction dashboard using Streamlit and Scikit-learn for Diabetes, Heart Disease, and Parkinson's risk screening. Implemented secure login/signup, dynamic YAML-based model and feature configuration, symptom triage, prediction history, and CSV/JSON report exports without hardcoded model paths.

<div align="right"><a href="#-table-of-contents">↑ back to top</a></div>

---

<div align="center">

> ⚕️ For educational and prototype screening support only — not a diagnosis, treatment, or emergency medical tool. Always consult a qualified healthcare professional.

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00A8A8,100:0F4C81&height=120&section=footer" width="100%" />

</div>