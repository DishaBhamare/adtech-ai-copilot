from services.document_processor import extract_text, chunk_text
from services.embedding_service import generate_embedding
from services.retrieval import retrieve_relevant_chunks
from services.answer_service import generate_answer

pdf_path = "data/documents/openrtb_intro.pdf"

content = extract_text(pdf_path)
chunks = chunk_text(content)

documents = []

for chunk in chunks:
    embedding = generate_embedding(chunk["text"])

    documents.append({
        "text": chunk["text"],
        "embedding": embedding,
        "page": chunk["page"]
    })

question = "How does real-time bidding work?"

retrieved_chunks = retrieve_relevant_chunks(
    question,
    documents
)
print("\nRetrieved chunks:", len(retrieved_chunks))

for chunk in retrieved_chunks:
    print("\nScore:", chunk["score"])
    print("Text:", chunk["text"])

answer = generate_answer(
    question,
    retrieved_chunks
)

print("\nQuestion:", question)
print("\nAnswer:", answer)