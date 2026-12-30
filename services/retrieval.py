from services.embedding_service import generate_embedding
from services.similarity import cosine_similarity

def retrieve_relevant_chunks(question, documents, top_k=3, threshold=0.65):
    question_embedding = generate_embedding(question)

    results = []

    for document in documents:
        score = cosine_similarity(
            question_embedding,
            document["embedding"]
        )

        if score >= threshold:
         results.append({
        "text": document["text"],
        "score": score
    })
    

    results.sort(key=lambda x: x["score"], reverse=True)

    return results[:top_k]