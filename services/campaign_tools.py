
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

from services.campaign_analytics import (
    get_campaign_insights,
    get_campaign_details,
    compare_campaigns,
    get_campaign_recommendation,
    get_campaign_summary
)

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def answer_with_campaign_tools(question, campaign_df, chat_history=None):

    def campaign_insights(metric: str) -> str:
        """
        Find campaign insights using CTR, CPC, or CPM.
        """
        return get_campaign_insights(campaign_df, metric)

    def campaign_details(campaign_name: str) -> str:
        """
        Get detailed information about a specific campaign.
        """
        return str(
            get_campaign_details(campaign_df, campaign_name)
        )

    def compare_campaigns_tool(
        campaign1_name: str,
        campaign2_name: str
    ) -> str:
        """
        Compare the performance of two advertising campaigns.
        """
        return str(
            compare_campaigns(
                campaign_df,
                campaign1_name,
                campaign2_name
            )
        )

    def campaign_recommendation() -> str:
        """
        Recommend the campaign with the highest CTR.
        """
        return str(
            get_campaign_recommendation(campaign_df)
        )

    def campaign_summary() -> str:
        """
        Get an overall summary of all advertising campaigns.
        """
        return str(
            get_campaign_summary(campaign_df)
        )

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

Use campaign_insights for questions about highest or lowest
CTR, CPC, or CPM.

Use campaign_details when the user asks about a specific
campaign's information or performance.

Use compare_campaigns_tool when the user asks to compare
two campaigns.

Use campaign_recommendation when the user asks for a
campaign recommendation.

Use campaign_summary when the user asks for an overall
campaign summary or total campaign performance.

STRICT RULES:
1. Never invent campaign metrics. Only use tool results.
2. Do not calculate or modify metrics yourself.
3. If a tool returns None for a metric, clearly state
   that the metric cannot be calculated.
4. Do not treat an unavailable metric as zero.
5. Preserve the numerical values returned by Python tools.

Currency and formatting rules:
- All campaign spend, CPC, and CPM values are in Indian Rupees.
- Always use ₹ for monetary values.
- Never use $, USD, or dollars.
- CTR must always be displayed as a percentage.

Previous conversation:
{conversation}

Current question:
{question}

Answer clearly and concisely.
"""

    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            tools=[
                campaign_insights,
                campaign_details,
                compare_campaigns_tool,
                campaign_recommendation,
                campaign_summary
            ]
        )
    )

    response = chat.send_message(prompt)

    return response.text
