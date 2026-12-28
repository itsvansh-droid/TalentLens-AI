"""Tests for the main logic of TalentLens AI."""

import io

import pytest
from pypdf import PdfWriter

from src.matcher import calculate_scores
from src.pdf_reader import PDFReadError, extract_text_from_pdf
from src.ranker import rank_candidates
from src.skills import compare_skills, find_skills
from src.text_cleaner import clean_text
from src.vectorizer import create_tfidf_table

JOB = "Python developer with SQL and Git"


def test_broken_pdf_raises_error():
    with pytest.raises(PDFReadError):
        extract_text_from_pdf(io.BytesIO(b"this is not a pdf"))


def test_blank_pdf_raises_error():
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    buffer = io.BytesIO()
    writer.write(buffer)
    with pytest.raises(PDFReadError):
        extract_text_from_pdf(buffer)


def test_clean_text_removes_email_and_keeps_skills():
    cleaned = clean_text("I know C++ and Python. Mail: me@test.com")
    assert "c++" in cleaned
    assert "python" in cleaned
    assert "test.com" not in cleaned


def test_skills_do_not_match_parts_of_words():
    assert find_skills("JavaScript and github") == {"JavaScript"}


def test_excel_verb_is_not_a_skill():
    assert "Excel" not in find_skills("I want to excel in my career")
    assert "Excel" in find_skills("Advanced Excel and Tableau")


def test_matched_and_missing_skills():
    matched, missing = compare_skills(JOB, "I write Python and use Git")
    assert matched == ["Git", "Python"]
    assert missing == ["SQL"]


def test_better_resume_gets_rank_one():
    texts = ["I like cooking and music", "Python developer, SQL and Git"]
    documents = [clean_text(text) for text in [JOB] + texts]
    table = create_tfidf_table(documents, ["Job", "weak.pdf", "strong.pdf"])

    ranking = rank_candidates(calculate_scores(table), JOB, texts)

    assert ranking.iloc[0]["Candidate"] == "strong.pdf"
    assert ranking["Rank"].tolist() == [1, 2]