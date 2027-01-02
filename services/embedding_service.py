
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_embedding(text):

    if not text or not text.strip():
        raise ValueError("Text cannot be empty.")

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )

    if not response.embeddings:
        raise ValueError("Failed to generate text embedding.")

    return response.embeddings[0].values
