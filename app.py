import streamlit as st
from utils.pdf_extract import extract_text_from_pdf
from utils.ollama_built import analyze_resume_match
from utils.parser import extract_section


# Page Config

st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="wide"
)

st.title("📄 AI Resume Analyzer + ATS Matcher")
st.write("Upload resume and compare with job description using local AI (Ollama).")
st.spinner("Analyzing pdf and job description please wait.....")


# Sidebar

st.sidebar.header("Controls")

model = st.sidebar.selectbox(
    "Choose Model",
    ["llama3.1", "mistral", "qwen2.5:7b"]
)

uploaded_file = st.sidebar.file_uploader("Upload Resume (PDF)", type=["pdf"])

job_description = st.sidebar.text_area("Paste Job Description")

run = st.sidebar.button("Analyze")


# Main Logic

if run:

    if not uploaded_file or not job_description:
        st.warning("Please upload resume and job description.")
        st.stop()

    resume_text = extract_text_from_pdf(uploaded_file)
    
    result = analyze_resume_match(resume_text, job_description, model)
    
    score = extract_section(result, "MATCH_SCORE")
    match = extract_section(result, "MATCHING_SKILLS")
    missing = extract_section(result, "MISSING_SKILLS")
    fit = extract_section(result, "FIT_REASON")
    tips = extract_section(result, "IMPROVEMENT_TIPS")

    col1, col2 = st.columns(2)
    
    with col1:
        
        st.subheader(" Match Score ")
        st.markdown(f"## {score}%")

        st.subheader("✅ Matching Skills")
        st.write(match)

        st.subheader(" Missing Skills ")
        st.write(missing)

    with col2:
        st.subheader(" Fit Reason ")
        st.write(fit)

        st.subheader(" Improvement Tips ")
        st.write(tips)