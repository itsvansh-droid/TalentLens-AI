"""Remove personal details so they are not used for matching."""

import re

from src.skills import find_skills

# Lines starting with these labels are personal details
PERSONAL_LINE = re.compile(
    r"^\W*(name|dob|d\.o\.b\.?|date of birth|birth date|age|gender|sex|"
    r"marital status|nationality|religion|address|father'?s? name|"
    r"mother'?s? name)\s*[:\-]",
    re.IGNORECASE,
)

# Words that can appear in a heading but are not a person's name
NOT_A_NAME = {
    "resume", "curriculum", "vitae", "cv", "profile", "data", "software", "web",
    "developer", "engineer", "analyst", "scientist", "designer", "manager",
    "consultant", "intern", "junior", "senior", "machine", "learning",
}


def find_name_words(text: str) -> set[str]:
    """Guess the candidate's name from the first line of the resume."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return set()

    words = lines[0].split()
    # A name is written in CAPITALS, or is alone on a short first line
    capitals = []
    for word in words:
        if len(word) > 1 and word.isupper():
            capitals.append(word)
        else:
            break
    candidates = capitals or (words if len(words) <= 4 else [])

    names = {word.strip(".,|:-").lower() for word in candidates}
    return {
        name for name in names
        if name and name not in NOT_A_NAME and not find_skills(name)
    }


def remove_personal_info(text: str) -> str:
    """Return the text without name, date of birth and similar details."""
    names = find_name_words(text)
    lines = [line for line in text.splitlines() if not PERSONAL_LINE.match(line.strip())]
    text = "\n".join(lines)
    text = re.sub(r"\b\d{1,2}[/.-]\d{1,2}[/.-]\d{2,4}\b", " ", text)  # dates
    for name in names:
        text = re.sub(
            rf"(?<![A-Za-z]){re.escape(name)}(?![A-Za-z])", " ", text, flags=re.IGNORECASE
        )
    return text