from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from modules.skill_extractor import extract_skills


def compare_skills(resume_text, job_description):

    # Extract skills from both texts
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    # Find matching skills
    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    # Find missing skills
    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    # Calculate skill match percentage
    if len(job_skills) > 0:
        match_percentage = (
            len(matched_skills) / len(job_skills)
        ) * 100
    else:
        match_percentage = 0

    # Calculate NLP similarity using TF-IDF
    if resume_text.strip() and job_description.strip():

        documents = [resume_text, job_description]

        vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        tfidf_matrix = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )[0][0]

        similarity_percentage = similarity * 100

    else:
        similarity_percentage = 0

    return (
        matched_skills,
        missing_skills,
        match_percentage,
        similarity_percentage
    )