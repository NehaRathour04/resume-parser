import io
import pdfplumber


def extract_text(file_bytes: bytes) -> str:
    """
    Extract text from a digital PDF using pdfplumber.
    Returns raw text string.
    """
    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            pages_text = []
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    pages_text.append(page_text)
            text = "\n\n".join(pages_text)
    except Exception as e:
        raise RuntimeError(f"Could not read PDF: {e}")

    if not text or len(text.strip()) < 30:
        raise ValueError(
            "No readable text found in this PDF. "
            "Make sure it is a digital PDF (created in Word, Canva, etc.), not a scanned one."
        )

    return text.strip()