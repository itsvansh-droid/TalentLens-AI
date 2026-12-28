"""Find matched and missing skills."""

import re

# Skill name -> words that mean this skill. Add your own skills here.
SKILLS = {
    "Python": ["python"],
    "Java": ["java"],
    "C++": ["c++"],
    "JavaScript": ["javascript"],
    "HTML": ["html"],
    "CSS": ["css"],
    "SQL": ["sql", "mysql", "postgresql"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "NLP": ["nlp", "natural language processing"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "scikit learn", "sklearn"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Data Analysis": ["data analysis", "data analytics"],
    "Excel": ["excel"],
    "Power BI": ["power bi"],
    "Tableau": ["tableau"],
    "Git": ["git"],
    "Docker": ["docker"],
    "AWS": ["aws", "amazon web services"],
    "Streamlit": ["streamlit"],
}


def find_skills(text: str) -> set[str]:
    """Return all known skills that appear in the text."""
    text = text.lower()
    text = re.sub(r"\S*(@|\.com|www\.)\S*", " ", text)  # ignore emails and links
    text = " ".join(text.split())  # join words split across lines
    # "excel at" and "to excel" are normal English, not the Excel tool
    text = re.sub(r"\b(to excel|excel (at|in))\b", " ", text)

    found = set()
    for skill, words in SKILLS.items():
        for word in words:
            # The word must not be a part of a bigger word
            pattern = rf"(?<![a-z0-9]){re.escape(word)}(?![a-z0-9+#])"
            if re.search(pattern, text):
                found.add(skill)
                break
    return found


def compare_skills(job_text: str, resume_text: str) -> tuple[list[str], list[str]]:
    """Return (matched skills, missing skills) for one resume."""
    job_skills = find_skills(job_text)
    resume_skills = find_skills(resume_text)
    matched = sorted(job_skills & resume_skills)
    missing = sorted(job_skills - resume_skills)
    return matched, missing