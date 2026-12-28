"""Compare resumes with the job description."""

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


def calculate_scores(table: pd.DataFrame) -> pd.DataFrame:
    """Return a match score (0 to 100) for every resume.

    The first row of the table must be the job description.
    """
    job = table.iloc[[0]]
    resumes = table.iloc[1:]
    scores = cosine_similarity(job, resumes)[0] * 100
    return pd.DataFrame({"Candidate": resumes.index, "Match Score (%)": scores.round(2)})