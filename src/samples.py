"""Made-up resumes so that anyone can try the app without a PDF."""

import io

SAMPLE_JOB = (
    "Looking for a Python developer with SQL, Machine Learning, Pandas and Git skills."
)

SAMPLE_RESUMES = {
    "Sample_A.pdf": [
        "SAMPLE CANDIDATE A",
        "SKILLS",
        "Python, SQL, Machine Learning, Pandas, NumPy, Git",
        "WORK EXPERIENCE",
        "ML Engineer | Sample Company | 2022 - Present",
        "EDUCATION",
        "B.Tech Computer Science",
    ],
    "Sample_B.pdf": [
        "SAMPLE CANDIDATE B",
        "SKILLS",
        "Python, SQL, Pandas, Excel, Tableau, Git",
        "WORK EXPERIENCE",
        "Data Analyst | Demo Company | 2024 - Present",
        "EDUCATION",
        "B.Sc Information Systems",
    ],
    "Sample_C.pdf": [
        "SAMPLE CANDIDATE C",
        "SKILLS",
        "Python, HTML, CSS, Git",
        "EDUCATION",
        "B.Tech Computer Science",
    ],
}


def make_pdf(lines: list[str]) -> bytes:
    """Build a small one page PDF. Lines must not contain brackets."""
    text = " T* ".join(f"({line}) Tj" for line in lines)
    content = f"BT /F1 12 Tf 16 TL 50 780 Td {text} ET"
    objects = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] "
        "/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        f"<< /Length {len(content)} >>\nstream\n{content}\nendstream",
    ]

    pdf, offsets = "%PDF-1.4\n", []
    for number, body in enumerate(objects, start=1):
        offsets.append(len(pdf))
        pdf += f"{number} 0 obj\n{body}\nendobj\n"

    start = len(pdf)
    pdf += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n"
    pdf += "".join(f"{offset:010d} 00000 n \n" for offset in offsets)
    pdf += f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
    pdf += f"startxref\n{start}\n%%EOF"
    return pdf.encode("ascii")


def sample_files() -> list[io.BytesIO]:
    """Return the sample resumes in the same form as uploaded files."""
    files = []
    for name, lines in SAMPLE_RESUMES.items():
        pdf_file = io.BytesIO(make_pdf(lines))
        pdf_file.name = name
        files.append(pdf_file)
    return files
