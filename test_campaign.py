from services.campaign_analytics import (
    load_campaign_data,
    calculate_campaign_metrics,
    get_best_campaign
)

# Load CSV data
df = load_campaign_data("data/datasets/campaign_data.csv")

# Calculate CTR, CPC and CPM
df = calculate_campaign_metrics(df)

print("Campaign Analytics:")
print(df)

# Find the campaign with the highest CTR
best = get_best_campaign(df)

print("\nBest Campaign:", best)