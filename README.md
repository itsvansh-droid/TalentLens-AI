# TalentLens AI

## [Live Demo: Open the App](https://talentlens-ai-vansh.streamlit.app/)


Smart Resume Screening and Candidate Ranking System built with Python, Scikit-learn and Streamlit.

## Features
- Upload multiple PDF resumes
- Match resumes with a job description using TF-IDF and Cosine Similarity
- Show matched and missing skills
- Estimate work experience from job dates
- Rank candidates and download the result as CSV
- Skip duplicate resumes

## Screenshots

### Dashboard
![Dashboard](images/dashboard.png)

### Candidate Ranking
![Candidate Ranking](images/ranking.png)

### Candidate Details
![Candidate Details](images/details.png)

## Tech Stack
Python, Pandas, Scikit-learn, PyPDF, Streamlit, Altair, Pytest

## Run Locally (Windows)
```powershell
git clone https://github.com/itsvansh-droid/TalentLens-AI.git
cd TalentLens-AI
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Run Tests
```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

## Limitations
- Scanned or image PDFs are not supported
- Only skills listed in `src/skills.py` are detected
- Matching is based on words, not meaning
- Experience is an estimate
- This is a screening aid. A person must make the final hiring decision

