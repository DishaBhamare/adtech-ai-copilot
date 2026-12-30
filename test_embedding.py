from services.document_processor import extract_text, chunk_text
from services.embedding_service import generate_embedding

pdf_path = "data/documents/openrtb_intro.pdf"

content = extract_text(pdf_path)
chunks = chunk_text(content)
documents = []

for chunk in chunks:
    embedding = generate_embedding(chunk)

    documents.append({
        "text": chunk,
        "embedding": embedding
    })

print("Total documents:", len(documents))
print("Stored text:", documents[0]["text"])
print("Embedding dimensions:", len(documents[0]["embedding"]))