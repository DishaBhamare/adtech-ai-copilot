from services.document_processor import extract_text, chunk_text
from services.embedding_service import generate_embedding
from services.retrieval import retrieve_relevant_chunks
from services.answer_service import generate_answer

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

question = "What is the average CPM in India?"

retrieved_chunks = retrieve_relevant_chunks(
    question,
    documents
)

answer = generate_answer(
    question,
    retrieved_chunks
)

print("\nQuestion:", question)
print("\nAnswer:", answer)