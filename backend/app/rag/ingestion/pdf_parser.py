from pathlib import Path
import pymupdf

def extract_text(pdf_path: str) -> str:
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    with pymupdf.open(pdf_path) as document:
        pages_text = []

        for page in document:
            text = page.get_text()

            if text.strip():
                pages_text.append(text)

    return "\n".join(pages_text)