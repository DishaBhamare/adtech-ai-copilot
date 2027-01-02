
import pandas as pd

from services.campaign_analytics import calculate_campaign_metrics
from services.campaign_tools import answer_with_campaign_tools


data = {
    "campaign": ["Campaign A", "Campaign B", "Campaign C"],
    "impressions": [10000, 20000, 15000],
    "clicks": [500, 200, 900],
    "spend": [1000, 2000, 1500]
}

df = pd.DataFrame(data)

df = calculate_campaign_metrics(df)


question = "Which campaign has the lowest CPM?"

answer = answer_with_campaign_tools(question, df)

print("Question:", question)
print("Gemini's Answer:", answer)
