"""Clean resume text before machine learning."""

import re

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS


def clean_text(text: str) -> str:
    """Return lowercase text without links, contacts, symbols and stop words."""
    text = text.lower()
    text = re.sub(r"(https?://|www\.)\S+", " ", text)  # links
    text = re.sub(r"\S+@\S+", " ", text)  # emails
    text = re.sub(r"\+?\d[\d\s()-]{8,}\d", " ", text)  # phone numbers
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)  # keeps c++, c#, node.js

    words = [word.strip(".") for word in text.split()]
    words = [word for word in words if word and word not in ENGLISH_STOP_WORDS]
    words = [word for word in words if re.search(r"[a-z0-9]", word)]
    return " ".join(words)
