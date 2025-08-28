import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from cyber_hunt import detect_analyze_respond, predict_attacks, load_model
from utils import ensure_features, NUMERIC_FEATURES
import joblib, os

st.set_page_config(page_title="AI for Cyber Hunt", page_icon="🛡️", layout="wide")
st.title("🛡️ AI for Cyber Hunt — Detect, Analyze & Respond")

with st.expander("About this app"):
    st.write("Upload CSV logs or generate demo data, then run ML-based detection, attack-type analysis, and automated response.")

col1, col2 = st.columns(2)
with col1:
    uploaded = st.file_uploader("Upload CSV (optional)", type=["csv"])
with col2:
    gen_rows = st.number_input("Generate demo rows", min_value=100, max_value=5000, value=500, step=100)
    gen_btn = st.button("Generate demo data")

df = None
if uploaded is not None:
    df = pd.read_csv(uploaded)
elif gen_btn:
    df = build_synthetic_dataset(n=int(gen_rows))

if df is not None:
    st.subheader("Input preview")
    st.dataframe(df.head())

    # Ensure features and run predictions
    model = load_model()
    clean = ensure_features(df.copy())
    preds = predict_attacks(model, clean)
    st.subheader("Predictions")
    st.dataframe(preds.head())

    # Pie chart of attack types
    counts = preds["attack_type"].value_counts()
    fig = plt.figure()
    counts.plot(kind="pie", autopct="%1.1f%%")
    st.pyplot(fig)

    if st.button("Run Automated Response"):
        incidents = detect_analyze_respond(clean)
        st.success("Response actions executed. Preview below:")
        st.dataframe(incidents[["time","attack_type","confidence","tier","src_ip"]].head())
        st.download_button("Download full incident report (CSV)", incidents.to_csv(index=False).encode("utf-8"), "incident_report.csv", "text/csv")

else:
    st.info("Upload a CSV or click **Generate demo data** to proceed.")

st.caption("Model must be trained once with `python train_model.py`.")
