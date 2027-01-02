import pandas as pd
from services.campaign_analytics import get_campaign_details
from services.campaign_analytics import compare_campaigns
from services.campaign_analytics import get_campaign_recommendation
from services.campaign_analytics import get_campaign_summary
from services.campaign_analytics import (
    calculate_campaign_metrics,
    get_campaign_insights
)

data = {
    "campaign": ["Campaign A", "Campaign B", "Campaign C"],
    "impressions": [10000, 20000, 15000],
    "clicks": [500, 200, 900],
    "spend": [1000, 2000, 1500]
}

df = pd.DataFrame(data)
df = calculate_campaign_metrics(df)

print(get_campaign_insights(df, "CTR"))
print(get_campaign_insights(df, "CPC"))
print(get_campaign_insights(df, "CPM"))
print("\nCampaign B Details:")
print(get_campaign_details(df, "Campaign B"))
print("\nComparing Campaign A and Campaign B:")
print(compare_campaigns(df, "Campaign A", "Campaign B"))
print("\nCampaign Recommendation:")
print(get_campaign_recommendation(df))
print("\nOverall Campaign Summary:")
print(get_campaign_summary(df))