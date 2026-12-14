📄 AI Resume Analyzer & Job Matcher

An intelligent resume analysis application built using Python and NLP that compares resumes with job descriptions and provides useful improvement suggestions.

🚀 Live Demo

"Try AI Resume Analyzer" (https://ai-resume-analyzer-f39xdoycpe8naey7zfu5qj.streamlit.app/)

✨ Features

- PDF Resume Upload: Upload resumes in PDF format.
- Text Extraction: Extract resume content using PyMuPDF.
- Skill Detection: Identify technical skills from resumes.
- Skill Matching: Compare resume skills with job requirements.
- Match Percentage: Calculate the percentage of matching skills.
- NLP Text Similarity: Use TF-IDF and Cosine Similarity to measure text similarity.
- Missing Skills: Identify skills required by the job but not detected in the resume.
- Improvement Suggestions: Generate suggestions based on missing skills.

🛠️ Technologies Used

- Python
- Streamlit
- Scikit-learn
- TF-IDF
- Cosine Similarity
- PyMuPDF
- Regular Expressions

⚙️ How It Works

1. Upload a PDF resume.
2. Paste the job description.
3. Extract text from the uploaded resume.
4. Detect technical skills.
5. Compare resume skills with job requirements.
6. Calculate skill match and NLP similarity scores.
7. Display missing skills and improvement suggestions.

💻 Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Navigate to the project folder:

cd AI-Resume-Analyzer

Install dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py

📁 Project Structure

AI-Resume-Analyzer/
│
├── modules/
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── job_matcher.py
│   └── recommendations.py
│
├── app.py
├── requirements.txt
└── .gitignore

📌 Note

The skill matching component uses a predefined list of technical skills. NLP similarity is calculated using TF-IDF and Cosine Similarity. These scores are indicative and do not predict hiring outcomes.

👩‍💻 Author

Developed as an AI/ML portfolio project.

📸 Project Screenshots

1. Application Dashboard

"Dashboard" (images/Screenshot%202026-12-14%20205445.png)

2. Resume Analysis

"Resume Analysis" (images/Screenshot%202026-12-14%20205506.png)

3. Skill Matching Results

"Skill Matching" (images/Screenshot%202026-12-14%20205529.png)

4. Improvement Suggestions

"Recommendations" (images/Screenshot%202026-12-14%20205547.png)
