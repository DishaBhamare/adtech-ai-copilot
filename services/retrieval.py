
from services.embedding_service import generate_embedding
from services.similarity import cosine_similarity


def retrieve_relevant_chunks(
    question,
    documents,
    top_k=3,
    threshold=0.50
):

    if not documents:
        return []

    if top_k <= 0:
        return []

    if not 0 <= threshold <= 1:
        raise ValueError("Threshold must be between 0 and 1.")

    question_embedding = generate_embedding(question)

    results = []

    for document in documents:

        score = cosine_similarity(
            question_embedding,
            document["embedding"]
        )

        results.append({
            "text": document["text"],
            "score": round(score, 4),
            "page": document["page"]
        })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    results = [
        result for result in results
        if result["score"] >= threshold
    ]

    return results[:top_k]
