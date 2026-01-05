import streamlit as st

# ---- Import our modules ----
from features import analyze_sequence
from rules import assess_off_target_risk
from ml_model import predict_ml_risk

# ---- Streamlit UI ----
st.set_page_config(page_title="CRISPR-Guard", layout="centered")

st.title("🧬 CRISPR-Guard")
st.caption("Explainable off-target risk analysis for CRISPR gRNAs")

# ---- Input ----
gRNA = st.text_input("Enter 20-nt gRNA sequence").upper()

# ---- Optional PAM info ----
pam_ok = st.checkbox("Target site contains SpCas9-compatible PAM (NGG)", value=True)

if st.button("Analyze"):

    if len(gRNA) != 20:
        st.error("❌ gRNA must be exactly 20 nucleotides long")

    else:
        # ---- Feature extraction ----
        features = analyze_sequence(gRNA)

        # ---- Heuristic risk ----
        heuristic_risk, score = assess_off_target_risk(features)

        # ---- ML prediction ----
        ml_risk, confidence = predict_ml_risk(features)

        # ---- Risk Assessment ----
        st.subheader("🔍 Risk Assessment")

        if heuristic_risk == "LOW":
            st.success("🟢 Heuristic Risk: LOW")
        elif heuristic_risk == "MEDIUM":
            st.warning("🟡 Heuristic Risk: MEDIUM")
        else:
            st.error("🔴 Heuristic Risk: HIGH")

        st.write("**ML Risk Prediction:**", ml_risk)
        st.write("**ML Confidence:**", confidence)

        # ---- PAM warning ----
        if not pam_ok:
            st.warning("⚠️ Target site lacks NGG PAM — SpCas9 activity may be invalid")

        # ---- GC Content visual ----
        st.subheader("📊 GC Content")
        st.progress(min(int(features["gc_content"]), 100))
        st.write(f"GC Content: {features['gc_content']}%")

        # ---- Feature display ----
        st.subheader("📊 Extracted Features")
        st.json(features)

        # ---- Explanation ----
        st.subheader("🧠 Explanation")
        st.write(
            f"This gRNA shows **{heuristic_risk} off-target risk** based on GC content, "
            f"seed-region composition, and repetitive motif presence. "
            f"In parallel, a machine learning model predicts **{ml_risk} risk** "
            f"with a confidence score of **{confidence}**, providing an independent AI-based assessment."
        )

        # ---- Suggested Safer gRNA ----
        if heuristic_risk != "LOW":
            st.subheader("🧬 Suggested Safer gRNA")

            safer_grna = list(gRNA)
            for i in range(len(safer_grna) - 1, -1, -1):
                if safer_grna[i] == "G":
                    safer_grna[i] = "A"
                    break

            safer_grna = "".join(safer_grna)

            st.code(safer_grna)
            st.caption(
                "Simple heuristic: reducing terminal G nucleotides may lower off-target binding risk."
            )

        st.caption("⚠️ Educational & research use only")
