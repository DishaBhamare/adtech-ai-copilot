
import re
from pypdf import PdfReader


def extract_text(pdf_path):
    reader = PdfReader(pdf_path)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        if text and text.strip():
            pages.append({
                "page": page_number,
                "text": text.strip()
            })

    return pages


def chunk_text(pages, chunk_size=300, overlap=1):

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap < 0:
        raise ValueError("Overlap cannot be negative.")

    chunks = []

    for page in pages:
        sentences = re.split(
            r'(?<=[.!?])\s+',
            page["text"].strip()
        )

        current_chunk = []

        for sentence in sentences:

            candidate = " ".join(current_chunk + [sentence])

            if len(candidate) > chunk_size and current_chunk:

                chunks.append({
                    "text": " ".join(current_chunk),
                    "page": page["page"]
                })

                current_chunk = (
                    current_chunk[-overlap:] if overlap else []
                )

            current_chunk.append(sentence)

        if current_chunk:
            chunks.append({
                "text": " ".join(current_chunk),
                "page": page["page"]
            })

    return chunks
