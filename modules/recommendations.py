def generate_recommendations(missing_skills):

    recommendations = []

    # Give specific suggestions for missing skills
    skill_suggestions = {
        "Python": "Learn Python fundamentals and build small automation projects.",
        "Java": "Practice Java programming and build an object-oriented application.",
        "C++": "Practice C++ fundamentals and solve data structure problems.",
        "SQL": "Learn SQL queries, joins, grouping and database management.",
        "Machine Learning": "Study supervised and unsupervised learning and build a prediction model.",
        "Deep Learning": "Learn neural networks and build a basic deep learning project.",
        "Data Analysis": "Practice data cleaning, visualization and exploratory data analysis.",
        "Pandas": "Learn data manipulation using Pandas and analyze a real dataset.",
        "NumPy": "Practice numerical operations and array manipulation using NumPy.",
        "Scikit-learn": "Build machine learning models using Scikit-learn.",
        "TensorFlow": "Learn TensorFlow and build a basic neural network.",
        "PyTorch": "Practice building and training neural networks using PyTorch.",
        "HTML": "Learn HTML and create a structured web page.",
        "CSS": "Practice CSS styling and create a responsive webpage.",
        "JavaScript": "Learn JavaScript fundamentals and add interactive features to a webpage.",
        "Git": "Learn Git commands and practice version control.",
        "GitHub": "Upload your projects to GitHub with clear README files.",
        "Streamlit": "Build interactive Python applications using Streamlit.",
        "Excel": "Practice Excel formulas, pivot tables and data analysis.",
        "Power BI": "Create interactive dashboards using Power BI.",
        "Tableau": "Practice data visualization by creating Tableau dashboards.",
        "Data Structures": "Practice arrays, linked lists, stacks, queues and trees."
    }

    for skill in missing_skills:

        suggestion = skill_suggestions.get(
            skill,
            f"Learn {skill} and build a practical project using it."
        )

        recommendations.append(
            f"📌 {skill}: {suggestion}"
        )

    # If no skills are missing
    if not recommendations:

        recommendations.append(
            "🎉 Your resume covers all the technical skills "
            "identified in this job description!"
        )

        recommendations.append(
            "💡 Keep improving your projects, practical experience "
            "and problem-solving skills."
        )

    return recommendations