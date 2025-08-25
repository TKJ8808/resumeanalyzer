import streamlit as st
import fitz  # PyMuPDF
from sklearn.feature_extraction.text import CountVectorizer

st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")
keywords = st.text_area("Enter Job Description Keywords (comma separated)", "Python, Machine Learning, SQL")

if uploaded_file:
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()

    st.subheader("Extracted Resume Text")
    st.write(text[:500] + "...")

    kw_list = [k.strip().lower() for k in keywords.split(",")]
    score = sum(1 for k in kw_list if k in text.lower())

    st.success(f"Resume Score: {score}/{len(kw_list)} keywords matched")
