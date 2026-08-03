"""
Resume parsing: turns a PDF / DOCX / TXT file (bytes or path) into raw text.

Text-layer extraction is tried first (fast, accurate). If a PDF has little
or no extractable text (i.e. it's a scanned image), we fall back to OCR.
"""

from pathlib import Path
from io import BytesIO

import fitz  # PyMuPDF
import pdfplumber
import docx  # python-docx

from utils import clean_text
import tempfile

# EasyOCR is imported lazily inside _ocr_pdf() because it's slow to import
# and pulls in torch — no need to pay that cost unless OCR is actually used.

MIN_CHARS_BEFORE_OCR = 40  # if pdfplumber/PyMuPDF extract less than this, assume scanned


def parse_resume(file_path: str | Path) -> str:
    """Entry point: dispatch on file extension and return cleaned text."""
    file_path = Path(file_path)
    suffix = file_path.suffix.lower()

    if suffix == ".pdf":
        return _parse_pdf(file_path)
    elif suffix == ".docx":
        return _parse_docx(file_path)
    elif suffix == ".txt":
        return _parse_txt(file_path)
    else:
        raise ValueError(f"Unsupported file type: {suffix}")


def _parse_pdf(file_path: Path) -> str:
    text = _extract_pdf_text_pdfplumber(file_path)

    if len(text.strip()) < MIN_CHARS_BEFORE_OCR:
        # Fall back to PyMuPDF's extractor in case pdfplumber missed something
        text = _extract_pdf_text_pymupdf(file_path)

    if len(text.strip()) < MIN_CHARS_BEFORE_OCR:
        # Likely a scanned/image-only PDF — OCR it
        text = _ocr_pdf(file_path)

    return clean_text(text)


def _extract_pdf_text_pdfplumber(file_path: Path) -> str:
    chunks = []
    with pdfplumber.open(str(file_path)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            chunks.append(page_text)
    return "\n".join(chunks)


def _extract_pdf_text_pymupdf(file_path: Path) -> str:
    chunks = []
    doc = fitz.open(str(file_path))
    for page in doc:
        chunks.append(page.get_text())
    doc.close()
    return "\n".join(chunks)


def _ocr_pdf(file_path: Path) -> str:
    import easyocr  # lazy import
    import numpy as np

    reader = easyocr.Reader(["en"], gpu=False)
    doc = fitz.open(str(file_path))

    chunks = []
    for page in doc:
        # Render page to an image at 2x zoom for better OCR accuracy
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
        img_array = np.frombuffer(pix.samples, dtype=np.uint8).reshape(
            pix.height, pix.width, pix.n
        )
        results = reader.readtext(img_array, detail=0)
        chunks.append(" ".join(results))
    doc.close()
    return "\n".join(chunks)


def _parse_docx(file_path: Path) -> str:
    document = docx.Document(str(file_path))
    paragraphs = [p.text for p in document.paragraphs]

    # Tables sometimes hold skills/experience laid out in cells
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    paragraphs.append(cell.text)

    return clean_text("\n".join(paragraphs))


def _parse_txt(file_path: Path) -> str:
    raw = file_path.read_bytes()
    for encoding in ("utf-8", "latin-1"):
        try:
            return clean_text(raw.decode(encoding))
        except UnicodeDecodeError:
            continue
    return clean_text(raw.decode("utf-8", errors="ignore"))


def parse_resume_bytes(file_bytes: bytes, filename: str) -> str:
    """Same as parse_resume but for in-memory bytes (used by the API upload endpoint)."""
    tmp_path = Path(tempfile.gettempdir()) / filename
    tmp_path.write_bytes(file_bytes)
    try:
        return parse_resume(tmp_path)
    finally:
        tmp_path.unlink(missing_ok=True)
