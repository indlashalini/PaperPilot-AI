
import re
from pypdf import PdfReader


def extract_text(uploaded_file):
    filename = uploaded_file.name.lower()

    if not filename.endswith(".pdf"):
        raise ValueError("PaperPilot AI currently supports PDF files only.")

    reader = PdfReader(uploaded_file)

    pages = [page.extract_text() or "" for page in reader.pages]
    text = "\n".join(pages).strip()

    if not text:
        raise ValueError(
            "No selectable text was found. This PDF may be scanned or image-based."
        )

    return text


def get_document_stats(text):
    words = re.findall(r"\b[\w'-]+\b", text)
    sentences = re.split(r"[.!?]+", text)

    return {
        "characters": len(text),
        "words": len(words),
        "sentences": len([s for s in sentences if s.strip()])
    }
