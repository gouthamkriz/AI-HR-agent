import docx2txt
import os
from io import BytesIO
from typing import IO
from pdfminer.high_level import extract_text
from fastapi import UploadFile


def parse_resume(file: UploadFile) -> str:
    """
    Parses a resume file (PDF or DOCX) and returns the extracted text.
    """
    file_extension = os.path.splitext(file.filename)[1].lower()

    # Store the file content in a BytesIO object so we can read it multiple times if needed
    file_content = file.file.read()
    file_stream = BytesIO(file_content)

    if file_extension == ".pdf":
        return _parse_pdf(file_stream)
    elif file_extension == ".docx":
        return _parse_docx(file_stream)
    else:
        return "Unsupported file type"


def _parse_pdf(file_stream: IO) -> str:
    """
    Parses a PDF file and returns the extracted text.
    """
    try:
        text = extract_text(file_stream)
        # You may want to do some text cleaning here, e.g., removing extra whitespace
        return text.strip()
    except Exception as e:
        print(f"Error parsing PDF: {e}")
        return ""


def _parse_docx(file_stream: IO) -> str:
    """
    Parses a DOCX file and returns the extracted text.
    """
    try:
        text = docx2txt.process(file_stream)
        return text.strip()
    except Exception as e:
        print(f"Error parsing DOCX: {e}")
        return ""