
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_combined_answer(
    question,
    document_context,
    campaign_context
):

    prompt = f"""
You are an AdTech AI Copilot.

You have access to two independent sources of information.

DOCUMENT INFORMATION:
{document_context}

CAMPAIGN INFORMATION:
{campaign_context}

STRICT SOURCE RULES:

1. Use campaign information for campaign performance
   and numerical metrics.

2. Use document information for AdTech concepts,
   definitions, and formulas.

3. When a question requires both sources, use BOTH sources.

4. Answer every part of the user's question separately.

5. If campaign information is available, do not reject
   the campaign-related part because document information
   is missing.

6. If document information does not contain the answer,
   clearly state:
   "The uploaded documents do not contain enough information
   to answer this part."

7. Never use general knowledge to fill missing document information.

8. Never invent information, statistics, or campaign metrics.

9. Preserve numerical values returned by campaign tools.
   Do not independently recalculate them.

10. Display monetary values in Indian Rupees (₹).

11. Never attribute information to the uploaded documents
    unless it explicitly appears in DOCUMENT INFORMATION.

12. If campaign information is missing, do not invent
    campaign results.

13. If only one source supports the question, answer the
    supported part and clearly identify what is missing.

Question:
{question}

Provide a clear and concise answer.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text or "Unable to generate an answer. Please try again."
