import fitz


class PDFReadError(Exception):
    """Raised when a PDF cannot be opened or read."""


def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """Extract selectable text from a PDF held in memory."""
    if not pdf_bytes:
        raise PDFReadError("The uploaded file is empty.")

    try:
        with fitz.open(stream=pdf_bytes, filetype="pdf") as document:
            if document.is_encrypted:
                raise PDFReadError("This PDF is password-protected. Please upload an unlocked PDF.")

            pages = [page.get_text("text") for page in document]
            return "\n".join(pages).strip()
    except PDFReadError:
        raise
    except Exception as exc:
        raise PDFReadError("We couldn't read this PDF. Please check that it is a valid PDF file.") from exc
