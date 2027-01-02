
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def answer_campaign_question(question, campaign_context, chat_history=None):

    conversation = ""

    if chat_history:
        conversation = "\n".join(
            [
                f"{message['role']}: {message['content']}"
                for message in chat_history
            ]
        )

    prompt = f"""
You are an AdTech campaign analytics assistant.

CAMPAIGN DATA:
{campaign_context}

PREVIOUS CONVERSATION:
{conversation}

CURRENT QUESTION:
{question}

STRICT DATA RULES:

1. Use ONLY information available in CAMPAIGN DATA
   and PREVIOUS CONVERSATION.
2. Never invent campaign names, statistics, or metrics.
3. Never assume missing values or treat unavailable
   metrics as zero.
4. If the required information is unavailable,
   clearly say that the uploaded campaign data
   does not contain enough information to answer.
5. Do not invent calculations or campaign results.
6. Preserve the numerical values from the campaign data.

FOLLOW-UP RULES:

1. Read the previous conversation before answering.
2. If the user asks "Why?", explain the reason behind
   your immediately previous answer.
3. If the previous answer identified a campaign,
   assume "Why?" refers to why that campaign was selected.
4. Resolve references such as "it", "that campaign",
   and "compare it" using conversation history.
5. Answer follow-up questions directly.
6. Do not unnecessarily repeat previous answers.

CURRENCY AND FORMATTING:

- Display monetary values in Indian Rupees (₹).
- Never use $, USD, or dollars.
- Display CTR as a percentage (%).
- Do not change the values provided in the campaign data.

Answer clearly and concisely.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
