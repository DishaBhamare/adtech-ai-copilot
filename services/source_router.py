
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def select_source(question, chat_history):

    conversation = "\n".join(
        [
            f"{message['role']}: {message['content']}"
            for message in chat_history
        ]
    )

    prompt = f"""
You are a source selection assistant for an AdTech AI Copilot.

Available sources:
- document: Uploaded AdTech PDF documents.
- campaign: Uploaded campaign CSV data.
- both: Both PDF and CSV data are needed.

Follow these rules carefully:

1. Select BOTH when the question requires information
   from both the campaign CSV and uploaded PDF documents.

   Examples:
   - Which campaign has the highest CTR, and what does CTR mean?
   - Which campaign has the lowest CPC, and explain CPC.
   - Compare campaign performance and explain the relevant metrics.
   - Identify the best campaign and explain the advertising concept behind it.

2. Select CAMPAIGN when the question only requires:
   - Campaign performance.
   - CTR, CPC, CPM values.
   - Highest or lowest campaign.
   - Campaign comparisons.
   - Campaign recommendations.
   - Campaign summaries.
   - Impressions, clicks, or spend.

3. Select DOCUMENT when the question only requires:
   - OpenRTB explanations.
   - Programmatic advertising concepts.
   - Definitions of advertising terms.
   - Information from uploaded PDFs.

4. For follow-up questions, use conversation history
   to understand the context.

5. Do not select DOCUMENT just because a question
   asks for a metric definition if it ALSO asks
   for campaign data.

Previous conversation:
{conversation}

Current question:
{question}

Return ONLY one word:
document, campaign, or both.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    result = (response.text or "").strip().lower()

    if result not in ["document", "campaign", "both"]:
        return "both"

    return result
