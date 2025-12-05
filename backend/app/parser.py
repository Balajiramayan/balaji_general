from fastapi import UploadFile
import fitz  # PyMuPDF
import docx
from io import BytesIO


async def extract_text(file: UploadFile) -> str:
    # Read file contents once
    contents: bytes = await file.read()

    filename = file.filename.lower() if file.filename else ""

    # PDF HANDLING (PyMuPDF only)
    if filename.endswith(".pdf"):
        try:
            # Open PDF directly from bytes - no BytesIO wrapper needed
            pdf = fitz.open(stream=contents, filetype="pdf")

            # Extract text from all pages
            pages = [page.get_text() for page in pdf]
            text = "\n".join(pages).strip()
            
            # Close the PDF document
            pdf.close()

            if text:
                return text

            raise ValueError("PDF extracted empty text")

        except Exception as e:
            print(f"PDF extraction failed: {e}")
            raise ValueError(f"Unable to extract text from PDF: {str(e)}")

     # DOCX HANDLING
    elif filename.endswith((".docx", ".doc")):
        try:
            stream = BytesIO(contents)
            doc = docx.Document(stream)
            text = "\n".join(p.text for p in doc.paragraphs).strip()

            if text:
                return text

            raise ValueError("DOCX extracted empty text")

        except Exception as e:
            print(f"DOCX extraction failed: {e}")
            raise ValueError(f"Unable to extract text from DOCX: {str(e)}")

    # Unsupported formats
    else:
        raise ValueError(f"Unsupported file type: {file.filename}")