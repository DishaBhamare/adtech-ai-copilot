import pandas as pd
from services.campaign_analytics import calculate_campaign_metrics

invalid_data = pd.DataFrame({
    "campaign": ["Campaign A"],
    "impressions": [0],
    "clicks": [500],
    "spend": [1000]
})

try:
    calculate_campaign_metrics(invalid_data)
except ValueError as e:
    print("Validation working:", e)