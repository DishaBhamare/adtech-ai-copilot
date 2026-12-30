from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_answer(question, retrieved_chunks):
    context = "\n".join(
        [chunk["text"] for chunk in retrieved_chunks]
    )
    prompt = f"""
    You are an AdTech assistant.

    Answer the user's question using only the context provided below.

    If the answer is not available in the context, clearly say
    that the provided documents do not contain enough information.

    Context:
    {context}

    Question:
    {question}
    """
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text