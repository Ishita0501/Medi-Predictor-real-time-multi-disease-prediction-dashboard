from pathlib import Path
import time
import pandas as pd
import streamlit as st

from services import ModelService, SymptomService
from utils import (
    append_history, ensure_dir, export_record, load_history,
    load_users, load_yaml, make_hash, save_users, verify_password
)

CONFIG = load_yaml("variables/config.yaml")
FEATURES = load_yaml("variables/features.yaml")
SYMPTOMS = load_yaml("variables/symptoms.yaml")

APP = CONFIG.get("APP", {})
PATHS = CONFIG.get("PATHS", {})
MODELS = CONFIG.get("MODELS", {})

USERS_DB = PATHS.get("USERS_DB", "data/users/user_db.json")
HISTORY_DIR = ensure_dir(PATHS.get("HISTORY_DIR", "data/history"))
EXPORT_DIR = ensure_dir(PATHS.get("EXPORT_DIR", "data/exports"))

st.set_page_config(
    page_title=APP.get("TITLE", "Medi-Predictor"),
    page_icon=APP.get("PAGE_ICON", "🩺"),
    layout=APP.get("LAYOUT", "wide"),
)

def apply_style():
    st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg,#f8fafc,#ecfeff,#f0fdf4); color:#0f172a; }
    .hero { background: linear-gradient(135deg,#0f766e,#2563eb); padding:32px; border-radius:28px; color:white; margin-bottom:24px; box-shadow:0 18px 45px rgba(15,23,42,.16); }
    .hero h1,.hero p { color:white!important; margin:0; }
    .hero h1 { font-size:42px; margin-bottom:10px; }
    .info-card { background:white; border:1px solid #dbeafe; border-radius:20px; padding:20px; box-shadow:0 10px 28px rgba(15,23,42,.08); margin-bottom:18px; }
    .info-card h3 { color:#0f766e; margin-top:0; }
    [data-testid="stMetric"] { background:white; border-radius:18px; padding:16px; border:1px solid #dbeafe; box-shadow:0 8px 24px rgba(15,23,42,.08); }
    [data-testid="stSidebar"] { background:#0f172a; }
    [data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3,[data-testid="stSidebar"] p,[data-testid="stSidebar"] label,[data-testid="stSidebar"] span { color:#f8fafc!important; }
    [data-testid="stSidebar"] input,[data-testid="stSidebar"] textarea,[data-testid="stSidebar"] div[data-baseweb="select"] * { color:#0f172a!important; }
    .stButton button { border-radius:14px; background:linear-gradient(135deg,#0f766e,#2563eb); color:white; border:none; font-weight:700; }
    .stDownloadButton button { border-radius:14px; background:#0f172a; color:white; border:none; font-weight:700; }
    </style>
    """, unsafe_allow_html=True)

@st.cache_resource(show_spinner=False)
def get_model_service():
    return ModelService(MODELS)

@st.cache_resource(show_spinner=False)
def get_symptom_service():
    return SymptomService(SYMPTOMS)

def init_state():
    for k, v in {"logged_in": False, "username": "", "full_name": ""}.items():
        if k not in st.session_state:
            st.session_state[k] = v

def login_screen():
    st.markdown(f"""<div class="hero"><h1>{APP.get("NAME","Medi-Predictor")}</h1><p>Secure ML-powered health risk screening portal.</p></div>""", unsafe_allow_html=True)
    tab_login, tab_signup = st.tabs(["Login", "Create Account"])
    with tab_login:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login", type="primary"):
            users = load_users(USERS_DB)
            if username in users and verify_password(password, users[username]["password"]):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.full_name = users[username].get("name", username)
                st.success("Login successful.")
                time.sleep(0.5)
                st.rerun()
            else:
                st.error("Invalid username or password.")
    with tab_signup:
        full_name = st.text_input("Full Name")
        new_username = st.text_input("Choose Username")
        new_password = st.text_input("Choose Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        if st.button("Create Account"):
            users = load_users(USERS_DB)
            if not full_name or not new_username or not new_password:
                st.warning("Please fill all fields.")
            elif new_password != confirm_password:
                st.warning("Passwords do not match.")
            elif new_username in users:
                st.warning("Username already exists.")
            else:
                users[new_username] = {"name": full_name, "password": make_hash(new_password)}
                save_users(users, USERS_DB)
                st.success("Account created. Please login.")

def sidebar():
    with st.sidebar:
        st.title(APP.get("NAME", "Medi-Predictor"))
        st.caption(f"Version {APP.get('VERSION', '4.0')}")
        st.write(f"👤 {st.session_state.full_name}")
        st.divider()
        selected = st.radio("Navigate", [
            "Home Dashboard", "Symptom Checker", "Diabetes Prediction",
            "Heart Disease Prediction", "Parkinsons Prediction", "Prediction History"
        ])
        st.divider()
        if st.button("Log Out"):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.full_name = ""
            st.rerun()
    return selected

def render_hero():
    st.markdown(f"""<div class="hero"><h1>{APP.get("TITLE","Medi-Predictor")}</h1><p>{APP.get("DESCRIPTION","")}</p></div>""", unsafe_allow_html=True)

def home_dashboard():
    render_hero()
    st.markdown("""
    <div class="info-card">
      <h3>What this project does</h3>
      <p>This dashboard provides ML-based screening support for Diabetes, Heart Disease, and Parkinson's Disease. It also includes symptom triage, user history, and downloadable reports.</p>
    </div>
    """, unsafe_allow_html=True)
    history = load_history(HISTORY_DIR, st.session_state.username)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Diabetes Model", "Active")
    c2.metric("Heart Model", "Active")
    c3.metric("Parkinsons Model", "Active")
    c4.metric("User Predictions", len(history))
    st.info("Disclaimer: This app is for educational/prototype screening support only. It is not a medical diagnosis system.")

def render_input(feature, disease_key):
    key = f"{disease_key}_{feature['name']}"
    ftype = feature.get("type", "float")
    if ftype == "int":
        return st.number_input(feature["label"], min_value=int(feature.get("min", 0)), max_value=int(feature.get("max", 999)), value=int(feature.get("default", 0)), step=int(feature.get("step", 1)), key=key)
    if ftype == "float":
        return st.number_input(feature["label"], min_value=float(feature.get("min", 0.0)), max_value=float(feature.get("max", 999.0)), value=float(feature.get("default", 0.0)), step=float(feature.get("step", 0.01)), key=key)
    if ftype == "select":
        options = list(feature.get("options", {}).keys())
        default = feature.get("default", options[0])
        selected = st.selectbox(feature["label"], options, index=options.index(default) if default in options else 0, key=key)
        return feature["options"][selected]
    return st.text_input(feature["label"], key=key)

def prediction_page(disease_key, title):
    st.title(title)
    features = FEATURES[disease_key]
    groups = {}
    for feature in features:
        groups.setdefault(feature.get("group", "Inputs"), []).append(feature)

    values = {}
    tabs = st.tabs(list(groups.keys()))
    for tab, (group_name, group_features) in zip(tabs, groups.items()):
        with tab:
            cols = st.columns(2)
            for idx, feature in enumerate(group_features):
                with cols[idx % 2]:
                    values[feature["name"]] = float(render_input(feature, disease_key))

    if st.button(f"Analyze {title}", type="primary"):
        try:
            service = get_model_service()
            ordered_values = [values[f["name"]] for f in features]
            result = service.predict(disease_key, ordered_values)
            record = {"module": disease_key, "title": title, "inputs": values, "result": result}
            append_history(HISTORY_DIR, st.session_state.username, record)
            export_paths = export_record(record, EXPORT_DIR, disease_key)

            if result["is_positive"]:
                st.error(f"### {result['message']}")
            else:
                st.success(f"### {result['message']}")

            if result.get("probability") is not None:
                st.metric("Model Confidence", f"{result['probability'] * 100:.2f}%")

            st.json(result)
            c1, c2 = st.columns(2)
            c1.download_button("Download JSON Report", export_paths["json"].read_bytes(), file_name=export_paths["json"].name)
            c2.download_button("Download CSV Report", export_paths["csv"].read_bytes(), file_name=export_paths["csv"].name)
        except Exception as exc:
            st.error(f"Prediction failed: {exc}")

def symptom_checker():
    st.title("Intelligent Symptom Checker")
    st.warning("Emergency warning: If you have severe chest pain, breathing difficulty, stroke signs, loss of consciousness, or heavy bleeding, call emergency services immediately.")
    service = get_symptom_service()
    selected = st.multiselect("Select symptoms", service.all_symptoms())
    if st.button("Analyze Symptoms", type="primary"):
        if not selected:
            st.warning("Select at least one symptom.")
            return
        results = service.analyze(selected)
        record = {"module": "symptom_checker", "inputs": {"symptoms": selected}, "result": results}
        append_history(HISTORY_DIR, st.session_state.username, record)
        export_paths = export_record(record, EXPORT_DIR, "symptoms")
        if not results:
            st.info("No close match found. Consult a qualified doctor.")
        else:
            top = results[0]
            if top["severity"] == "Critical":
                st.error(f"### {top['condition']} — {top['severity']}")
            elif top["severity"] == "High":
                st.warning(f"### {top['condition']} — {top['severity']}")
            else:
                st.info(f"### {top['condition']} — {top['severity']}")
            st.write(f"**Advice:** {top['advice']}")
            st.write("**Matched symptoms:**", ", ".join(top["matched_symptoms"]))
            with st.expander("Other possible matches"):
                st.dataframe(pd.DataFrame(results), use_container_width=True)
            c1, c2 = st.columns(2)
            c1.download_button("Download JSON Report", export_paths["json"].read_bytes(), file_name=export_paths["json"].name)
            c2.download_button("Download CSV Report", export_paths["csv"].read_bytes(), file_name=export_paths["csv"].name)

def prediction_history():
    st.title("Prediction History")
    history = load_history(HISTORY_DIR, st.session_state.username)
    if not history:
        st.info("No prediction history yet.")
        return
    flat = [{"timestamp": h.get("timestamp"), "module": h.get("module"), "result": str(h.get("result", ""))[:180]} for h in history]
    st.dataframe(pd.DataFrame(flat), use_container_width=True)
    st.download_button("Download Full History JSON", data=json_dumps(history), file_name="prediction_history.json", mime="application/json")

def json_dumps(data):
    import json
    return json.dumps(data, indent=2)

def main():
    apply_style()
    init_state()
    if not st.session_state.logged_in:
        login_screen()
        return
    selected = sidebar()
    if selected == "Home Dashboard":
        home_dashboard()
    elif selected == "Symptom Checker":
        symptom_checker()
    elif selected == "Diabetes Prediction":
        prediction_page("diabetes", "Diabetes Risk Prediction")
    elif selected == "Heart Disease Prediction":
        prediction_page("heart", "Heart Disease Risk Prediction")
    elif selected == "Parkinsons Prediction":
        prediction_page("parkinsons", "Parkinson's Disease Prediction")
    elif selected == "Prediction History":
        prediction_history()

if __name__ == "__main__":
    main()
