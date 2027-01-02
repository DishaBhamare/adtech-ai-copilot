
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def rewrite_question(question, chat_history):

    conversation = ""

    if chat_history:
        conversation = "\n".join(
            [
                f"{message['role']}: {message['content']}"
                for message in chat_history
            ]
        )

    prompt = f"""
You are a question contextualization assistant.

Rewrite the user's latest question as a standalone question
using the previous conversation when necessary.

Rules:

1. If the question is already clear, keep its meaning unchanged.
2. Resolve references such as "it", "that", "why", and "its".
3. Use previous conversation to understand follow-up questions.
4. Do not answer the question.
5. Do not add facts that were not mentioned.
6. Preserve the user's original intent.
7. Return only the rewritten question.

Previous Conversation:
{conversation}

Latest Question:
{question}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return (response.text or question).strip()
