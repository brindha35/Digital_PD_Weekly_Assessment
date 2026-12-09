
from pathlib import Path

import fitz
import pytesseract
from PIL import Image
from docx import Document
from openpyxl import load_workbook
import io

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def load_document(path):
    """
    Load PDF, DOCX and Excel documents.
    Returns a list of dictionaries containing:
    text, source and page_or_section.
    """

    path = Path(path)
    extension = path.suffix.lower()
    source = path.name

    documents = []

    # PDF loading with OCR fallback
    if extension == ".pdf":

        pdf = fitz.open(path)

        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text().strip()

            # OCR fallback for scanned pages
            if not text:
                pix = page.get_pixmap(dpi=200)
                image = Image.open(
                    io.BytesIO(pix.tobytes("png"))
                )

                text = pytesseract.image_to_string(image).strip()

            documents.append({
                "text": text,
                "source": source,
                "page_or_section": f"Page {page_number}"
            })

        pdf.close()

    # DOCX loading
    elif extension == ".docx":

        document = Document(path)

        current_section = "General"

        for paragraph in document.paragraphs:

            text = paragraph.text.strip()

            if not text:
                continue

            if paragraph.style.name.startswith("Heading"):
                current_section = text

            documents.append({
                "text": text,
                "source": source,
                "page_or_section": current_section
            })

    # Excel loading
    elif extension in [".xlsx", ".xlsm"]:

        workbook = load_workbook(
            path,
            data_only=True,
            read_only=True
        )

        for sheet in workbook.worksheets:

            headers = None

            for row in sheet.iter_rows(values_only=True):

                if not any(value is not None for value in row):
                    continue

                if headers is None:
                    headers = [
                        str(value) if value is not None else f"column_{i+1}"
                        for i, value in enumerate(row)
                    ]
                    continue

                row_data = []

                for header, value in zip(headers, row):
                    row_data.append(f"{header}: {value}")

                documents.append({
                    "text": ", ".join(row_data),
                    "source": source,
                    "page_or_section": f"Sheet: {sheet.title}"
                })

        workbook.close()

    else:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    return documents
