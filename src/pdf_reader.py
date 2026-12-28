"""Read text from PDF resumes."""

from pypdf import PdfReader


class PDFReadError(Exception):
    """Raised when text cannot be read from a PDF."""


def extract_text_from_pdf(pdf_file) -> str:
    """Return all the text from one PDF file."""
    try:
        reader = PdfReader(pdf_file)
        if reader.is_encrypted and not reader.decrypt(""):
            raise PDFReadError("This PDF is password protected.")
        pages = [page.extract_text() or "" for page in reader.pages]
    except PDFReadError:
        raise
    except Exception as error:
        raise PDFReadError("This file is damaged or is not a valid PDF.") from error

    text = "\n".join(pages).strip()
    if not text:
        raise PDFReadError("No text found. It may be a scanned (image) PDF.")
    return text
