import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/run-ai-job-hunter"

st.set_page_config(page_title="AI Job Hunter", layout="wide")

st.title("🚀 AI Job Hunter")
st.write("Upload your resume and discover the best matching jobs.")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if uploaded_file is not None:

    st.info("Analyzing resume...")

    files = {"file": uploaded_file.getvalue()}

    response = requests.post(API_URL, files={"file": uploaded_file})

    data = response.json()

    st.success("Analysis Complete!")

    st.subheader("Detected Role")
    st.write(data["role_detected"])

    st.subheader("Extracted Skills")
    st.write(", ".join(data["skills"]))

    st.subheader("Top Job Matches")

    for job in data["jobs"]:

        st.markdown("---")

        st.markdown(f"### {job['job']} — {job['company']}")

        st.write("📍 Location:", job["location"])

        st.write("⭐ Match Score:", job["match_score"])

        st.subheader("Why You Match")

        for reason in job["match_explanation"]:
            st.write("•", reason)

        st.subheader("Missing Skills")

        for skill in job["missing_skills"]:
            st.write("•", skill)

        st.subheader("Tailored Resume Summary")

        st.write(job["tailored_resume_summary"])

        st.subheader("Recruiter Message")

        st.code(job["message"])

        st.write("🔎 Find Recruiter:")
        st.write(job["recruiter_search"])