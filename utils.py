from io import BytesIO

from pypdf import PdfReader
from docx import Document


def extract_pdf(file_bytes):
    reader = PdfReader(BytesIO(file_bytes))

    if reader.is_encrypted:
        raise ValueError(
            "Password-protected PDFs are not supported."
        )

    pages = []

    for page in reader.pages:
        pages.append(page.extract_text() or "")

    return "\n".join(pages)


def extract_docx(file_bytes):
    document = Document(BytesIO(file_bytes))

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
    ]

    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                paragraphs.append(cell.text)

    return "\n".join(paragraphs)


def extract_txt(file_bytes):
    return file_bytes.decode(
        "utf-8-sig",
        errors="replace"
    )


def extract_text(uploaded_file):

    file_name = uploaded_file.name.lower()
    file_bytes = uploaded_file.getvalue()

    if len(file_bytes) > 10 * 1024 * 1024:
        raise ValueError(
            "File size must be below 10 MB."
        )

    if file_name.endswith(".pdf"):
        text = extract_pdf(file_bytes)

    elif file_name.endswith(".docx"):
        text = extract_docx(file_bytes)

    elif file_name.endswith(".txt"):
        text = extract_txt(file_bytes)

    else:
        raise ValueError("Unsupported file format.")

    if not text.strip():
        raise ValueError(
            "No readable text found. "
            "For scanned PDFs, use OCR first "
            "or paste your resume manually."
        )

    return text
