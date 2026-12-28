"""Rank candidates from best to worst."""

import pandas as pd

from src.skills import compare_skills, find_skills


def rank_candidates(
    scores: pd.DataFrame, job_description: str, texts: list[str]
) -> pd.DataFrame:
    """Add skill details to the scores and sort the candidates.

    The texts must be in the same order as the rows of the scores table.
    """
    skills = [compare_skills(job_description, text) for text in texts]

    total = len(find_skills(job_description))

    ranking = scores.copy()
    ranking["Skill Match (%)"] = [
        round(len(matched) * 100 / total, 2) if total else 0.0
        for matched, _ in skills
    ]
    ranking["Skills Matched"] = [len(matched) for matched, _ in skills]
    ranking["Matched Skills"] = [", ".join(matched) or "None" for matched, _ in skills]
    ranking["Missing Skills"] = [", ".join(missing) or "None" for _, missing in skills]

    # Highest score first. If scores are equal, more matched skills comes first.
    ranking = ranking.sort_values(
        ["Match Score (%)", "Skills Matched"], ascending=False
    ).reset_index(drop=True)
    ranking.insert(0, "Rank", range(1, len(ranking) + 1))
    return ranking