"""Convert cleaned text into TF-IDF numbers."""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer


def create_tfidf_table(documents: list[str], names: list[str]) -> pd.DataFrame:
    """Return a table with one row per document and one column per word."""
    # \S+ keeps skills like c++, c# and r as words
    vectorizer = TfidfVectorizer(token_pattern=r"\S+")
    matrix = vectorizer.fit_transform(documents)
    return pd.DataFrame(
        matrix.toarray(), index=names, columns=vectorizer.get_feature_names_out()
    )


def top_keywords(table: pd.DataFrame, row: int, limit: int = 10) -> pd.DataFrame:
    """Return the most important words of one document."""
    scores = table.iloc[row]
    scores = scores[scores > 0].sort_values(ascending=False).head(limit)
    return pd.DataFrame({"Word": scores.index, "TF-IDF Score": scores.values.round(3)})