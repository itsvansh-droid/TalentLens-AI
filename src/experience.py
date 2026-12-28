"""Find the work experience written in a resume."""

import re
from datetime import date

import pandas as pd

MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
MONTH = r"(?:(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s*|(\d{1,2})/)?"
YEAR = r"((?:19|20)\d{2})"
DATE_RANGE = re.compile(
    rf"{MONTH}{YEAR}\s*(?:-|\u2013|\u2014|to)\s*(?:{MONTH}{YEAR}|(present|current|till date|now))",
    re.IGNORECASE,
)
EXPERIENCE_HEADING = re.compile(
    r"^((work|professional|relevant|industry|internship)\s+)?"
    r"(experience|employment|work history|employment history|internships?)$",
    re.IGNORECASE,
)
OTHER_HEADING = re.compile(
    r"\b(education|projects?|skills|certifications?|achievements?|summary|"
    r"objective|awards?|publications?|activities|interests|languages)\b",
    re.IGNORECASE,
)


def get_experience_lines(text: str) -> list[str]:
    """Return only the lines under the work experience heading."""
    lines, inside = [], False
    for line in text.splitlines():
        line = line.strip()
        heading = line.strip(" :-|")
        if EXPERIENCE_HEADING.match(heading):
            inside = True
        elif len(heading.split()) <= 4 and OTHER_HEADING.search(heading):
            inside = False
        elif inside and line:
            lines.append(line)
    return lines


def to_month_number(name, number, year, default: int = 1) -> int:
    """Convert a month and year into a single number."""
    if name:
        month = MONTHS.index(name.lower()) + 1
    elif number and 1 <= int(number) <= 12:
        month = int(number)
    else:
        month = default
    return int(year) * 12 + month


def calculate_years(lines: list[str], today: date | None = None) -> float:
    """Add up all job periods. Overlapping jobs are counted only once."""
    today = today or date.today()
    periods = []
    for match in DATE_RANGE.finditer("\n".join(lines)):
        name1, number1, year1, name2, number2, year2, present = match.groups()
        has_month = bool(name1 or number1)
        start = to_month_number(name1, number1, year1)
        if present:
            end = today.year * 12 + (today.month + 1 if has_month else 1)
        elif name2 or number2:
            end = to_month_number(name2, number2, year2) + 1
        else:
            end = to_month_number(None, None, year2)
        if end > start:
            periods.append((start, end))

    total, last_end = 0, 0
    for start, end in sorted(periods):
        total += max(0, end - max(start, last_end))
        last_end = max(last_end, end)
    return round(total / 12, 1)


def add_experience(
    scores: pd.DataFrame, texts: list[str], required_years: float
) -> pd.DataFrame:
    """Add experience columns. Rows must be in the same order as the texts."""
    years_list, checks, histories = [], [], []
    for text in texts:
        lines = get_experience_lines(text)
        years = calculate_years(lines)
        jobs = [line for line in lines if DATE_RANGE.search(line)]

        if not jobs:
            check = "Check manually"
        elif years >= required_years:
            check = "Meets requirement"
        else:
            check = "Below requirement"

        years_list.append(years if jobs else None)
        checks.append(check)
        histories.append("; ".join(jobs) or "Not found")

    result = scores.copy()
    result["Experience (years)"] = years_list
    result["Experience Check"] = checks
    result["Work History"] = histories
    return result