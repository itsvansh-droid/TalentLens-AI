"""TalentLens AI - main Streamlit app."""

import streamlit as st

from src.dashboard import (
    show_details_tab,
    show_keywords_tab,
    show_ranking_tab,
    show_summary,
)
from src.experience import add_experience
from src.matcher import calculate_scores
from src.pdf_reader import PDFReadError, extract_text_from_pdf
from src.privacy import remove_personal_info
from src.ranker import rank_candidates
from src.samples import SAMPLE_JOB, sample_files
from src.skills import find_skills
from src.text_cleaner import clean_text
from src.theme import show_theme
from src.vectorizer import create_tfidf_table


def read_resumes(uploaded_files) -> tuple[list[str], list[str], list[str]]:
    """Return names, original text and cleaned text of readable resumes."""
    names, texts, documents = [], [], []
    for pdf_file in uploaded_files:
        try:
            text = extract_text_from_pdf(pdf_file)
        except PDFReadError as error:
            st.error(f"{pdf_file.name}: {error}")
            continue

        if text in texts:
            st.warning(f"{pdf_file.name}: duplicate resume, skipped.")
            continue

        cleaned = clean_text(remove_personal_info(text))
        if not cleaned:
            st.warning(f"{pdf_file.name}: no useful words found.")
            continue

        names.append(pdf_file.name)
        texts.append(text)
        documents.append(cleaned)
    return names, texts, documents


def main() -> None:
    """Take inputs from the sidebar and show the dashboard."""
    st.set_page_config(page_title="TalentLens AI", page_icon=":mag:", layout="wide")
    show_theme()


    with st.sidebar:
        st.header("Inputs")
        job_description = st.text_area("Paste the job description", height=200)
        required_years = st.number_input(
            "Minimum experience (years)", min_value=0.0, value=0.0, step=0.5
        )
        uploaded_files = st.file_uploader(
            "Upload resumes (PDF only)", type=["pdf"], accept_multiple_files=True
        )

    if st.sidebar.toggle("Use sample resumes"):
        uploaded_files = sample_files()
        job_description = job_description or SAMPLE_JOB
        st.info(f"Demo mode with made-up resumes. Job description: {job_description}")

    cleaned_job = clean_text(job_description)
    if not cleaned_job or not uploaded_files:
        st.info("Add a job description and resumes in the sidebar to begin.")
        return

    with st.spinner("Analyzing resumes..."):
        names, texts, documents = read_resumes(uploaded_files)
        if not documents:
            return

        # The job description is the first row, resumes come after it
        table = create_tfidf_table(
            [cleaned_job] + documents, ["Job Description"] + names
        )
        scores = add_experience(calculate_scores(table), texts, required_years)
        ranking = rank_candidates(scores, job_description, texts)

    if not find_skills(job_description):
        st.warning("No known skills found in the job description.")

    show_summary(ranking)

    ranking_tab, details_tab, keywords_tab = st.tabs(
        ["Ranking", "Candidate Details", "Keywords"]
    )
    with ranking_tab:
        show_ranking_tab(ranking)
    with details_tab:
        show_details_tab(ranking)
    with keywords_tab:
        show_keywords_tab(table)


if __name__ == "__main__":
    main()




