import streamlit as st

st.set_page_config(
    page_title="BhashaPulse — Voice Screening Prototype",
    layout="wide",
)

st.title("BhashaPulse")
st.caption("Your Voice. Your Health. Your Language. — Screening aid, not a medical diagnosis.")

language = st.selectbox(
    "Preferred Explanation Language",
    options=["English", "Tamil", "Hindi"],
    index=0,
)

st.info(f"Selected language: {language}. Core pipeline modules will connect here in Phase 2–3.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Voice Sample & Quality Check")
    st.write("Recording/upload and quality gate will be wired here.")

with col2:
    st.subheader("2. Personal Baseline & Attention Level")
    st.write("Personal baseline comparison and Low/Medium/High attention rules will be wired here.")

st.subheader("3. Explanation, Speech & Optional Family Check-In")
st.write("Gemini explanation, translation, ElevenLabs audio, and human-confirmed check-in will be wired here.")