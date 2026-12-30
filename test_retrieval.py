from services.document_processor import extract_text, chunk_text
from services.embedding_service import generate_embedding
from services.retrieval import retrieve_relevant_chunks

pdf_path = "data/documents/adtech_metrics.pdf"

content = extract_text(pdf_path)
chunks = chunk_text(content)

documents = []

for chunk in chunks:
    embedding = generate_embedding(chunk)

    documents.append({
        "text": chunk,
        "embedding": embedding
    })

question = "What is CTR?"

results = retrieve_relevant_chunks(question, documents)

for result in results:
    print("Similarity:", result["score"])
    print("Text:", result["text"])
    print("----------------")
