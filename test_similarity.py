from services.similarity import cosine_similarity

A = [0, 0, 0]
B = [3, 2, 1]

score = cosine_similarity(A, B)

print("Similarity:", score)