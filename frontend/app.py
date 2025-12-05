import streamlit as st
import requests

st.title("Your Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])
jd_text = st.text_area("Paste Job Description", height=200)

if st.button("Analyze Resume"):
    if not uploaded_file or not jd_text.strip():
        st.error("Please upload a resume and paste a job description.")
    else:
        with st.spinner("Analyzing... This takes 15–40 seconds"):
            files = {"resume_file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
            data = {"job_description_text": jd_text}

            try:
                response = requests.post("http://localhost:8000/analyze", files=files, data=data, timeout=120)
                if response.status_code == 200:
                    result = response.json()

                    st.success("Analysis Complete!")
                    score = result["analysis"]["final_score"]
                    st.metric("Overall Match Score", f"{score}/100")

                    col1, col2 = st.columns(2)
                    with col1:
                        st.subheader("Decision")
                        st.info(result["analysis"]["decision"])
                    with col2:
                        st.subheader("Category Scores")
                        st.json(result["analysis"]["category_scores"])

                    st.subheader("Missing / Weak Areas")
                    st.json(result["mismatch_analysis"])

                    st.subheader("Improvement Suggestions")
                    for sugg in result["improvement_suggestions"]:
                        st.write("• " + sugg)

                else:
                    st.error(f"Backend error: {response.status_code}\n{response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Connection error: {e}")