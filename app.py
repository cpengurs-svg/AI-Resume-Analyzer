import streamlit as st

from modules.resume_parser import extract_text_from_pdf
from modules.skill_extractor import extract_skills
from modules.job_matcher import compare_skills
from modules.recommendations import generate_recommendations


# Page configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #f7f9fc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1 {
    color: #243b64;
    font-weight: 800;
}

h2, h3 {
    color: #243b64;
}

div[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #e2e8f0;
    padding: 20px;
    border-radius: 12px;
}

div[data-testid="stMetricValue"] {
    color: #2563eb;
}

.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 25px;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #1d4ed8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# Header
st.title("📄 AI Resume Analyzer")

st.write(
    "An intelligent resume analysis tool that compares "
    "your resume with job descriptions using Python and NLP."
)

st.caption("Resume Analysis • Skill Matching • NLP Similarity")

st.divider()


# Sidebar
with st.sidebar:
    st.title("About")

    st.write(
        "This application analyzes uploaded resumes, "
        "identifies technical skills and compares them "
        "with job requirements."
    )

    st.divider()

    st.write("**Technologies Used**")

    st.write(
        "Python\n\n"
        "Streamlit\n\n"
        "Scikit-learn\n\n"
        "TF-IDF\n\n"
        "Cosine Similarity\n\n"
        "PyMuPDF"
    )


# Main input section
st.header("Resume Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Upload Resume")

    resume = st.file_uploader(
        "Upload your resume in PDF format",
        type=["pdf"]
    )

with col2:
    st.subheader("2. Job Description")

    job_description = st.text_area(
        "Paste the job description",
        placeholder="Enter the job requirements here...",
        height=200
    )


# Analyze button
if st.button("🚀 Analyze Resume", use_container_width=True):

    if resume is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:

        try:
            resume_text = extract_text_from_pdf(resume)

            if not resume_text.strip():
                st.error(
                    "No readable text found in the PDF. "
                    "Please upload a text-based PDF."
                )

            else:

                skills = extract_skills(resume_text)

                (
                    matched_skills,
                    missing_skills,
                    match_percentage,
                    similarity_percentage
                ) = compare_skills(
                    resume_text,
                    job_description
                )

                recommendations = generate_recommendations(
                    missing_skills
                )

                st.success("Resume analyzed successfully!")

                st.divider()

                # Results dashboard
                st.header("Analysis Results")

                # Score cards
                score1, score2 = st.columns(2)

                with score1:
                    st.metric(
                        "Technical Skill Match",
                        f"{match_percentage:.1f}%"
                    )

                    st.progress(match_percentage / 100)

                with score2:
                    st.metric(
                        "NLP Text Similarity",
                        f"{similarity_percentage:.1f}%"
                    )

                    st.progress(similarity_percentage / 100)

                st.caption(
                    "Skill match measures detected required skills. "
                    "NLP similarity measures text similarity. "
                    "Neither score predicts hiring outcomes."
                )

                st.divider()

                # Skills section
                st.header("Detected Skills")

                if skills:
                    st.write(", ".join(skills))
                else:
                    st.info("No technical skills detected.")

                st.divider()

                # Match analysis
                st.header("Job Match Analysis")

                match_col, missing_col = st.columns(2)

                with match_col:
                    st.subheader("✅ Matching Skills")

                    if matched_skills:
                        for skill in matched_skills:
                            st.success(skill)
                    else:
                        st.info("No matching skills found.")

                with missing_col:
                    st.subheader("⚠️ Missing Skills")

                    if missing_skills:
                        for skill in missing_skills:
                            st.warning(skill)
                    else:
                        st.success("No missing skills detected.")

                st.divider()

                # Recommendations
                st.header("💡 Improvement Suggestions")

                for recommendation in recommendations:
                    st.info(recommendation)

                st.divider()

                # Extracted resume
                with st.expander("View Extracted Resume Text"):
                    st.text(resume_text)

        except Exception as error:
            st.error(
                f"An error occurred while analyzing the resume: {error}"
            )


# Footer
st.divider()

st.caption(
    "AI Resume Analyzer | Built with Python, Streamlit and Scikit-learn"
)