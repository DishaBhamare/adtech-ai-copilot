
import pandas as pd


def load_campaign_data(file):
    df = pd.read_csv(file)
    return df


def calculate_campaign_metrics(df):

    required_columns = [
        "campaign", "impressions", "clicks", "spend"
    ]

    # Check required columns
    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")

    # Work on a copy
    df = df.copy()

    # Check missing values
    if df[required_columns].isnull().any().any():
        raise ValueError("Campaign data contains missing values.")

    # Validate campaign names
    df["campaign"] = df["campaign"].astype(str).str.strip()

    if (df["campaign"] == "").any():
        raise ValueError("Campaign names cannot be empty.")

    if df["campaign"].duplicated().any():
        raise ValueError("Duplicate campaign names are not allowed.")

    # Validate numeric columns
    numeric_columns = ["impressions", "clicks", "spend"]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

        if df[column].isnull().any():
            raise ValueError(f"{column} must contain valid numbers.")

    # Validate metric values
    if (df["impressions"] <= 0).any():
        raise ValueError("Impressions must be greater than zero.")

    if (df["clicks"] < 0).any():
        raise ValueError("Clicks cannot be negative.")

    if (df["clicks"] > df["impressions"]).any():
        raise ValueError("Clicks cannot exceed impressions.")

    if (df["spend"] < 0).any():
        raise ValueError("Spend cannot be negative.")

    # Calculate campaign metrics
    df["CTR"] = (df["clicks"] / df["impressions"]) * 100

    df["CPC"] = (
        df["spend"] / df["clicks"].replace(0, float("nan"))
    )

    df["CPM"] = (df["spend"] / df["impressions"]) * 1000

    return df


def get_best_campaign(df):
    best_campaign = df.loc[df["CTR"].idxmax()]
    return best_campaign["campaign"]


def get_campaign_context(df):
    return df.to_string(index=False)


def get_campaign_insights(df, metric):

    metric = metric.upper()

    if metric not in ["CTR", "CPC", "CPM"]:
        return "Unsupported metric. Choose CTR, CPC, or CPM."

    if metric == "CTR":
        best_campaign = df.loc[df["CTR"].idxmax()]
        return (
            f"{best_campaign['campaign']} has the highest CTR "
            f"of {best_campaign['CTR']:.2f}%."
        )

    if metric == "CPC":
        valid_campaigns = df.dropna(subset=["CPC"])

        if valid_campaigns.empty:
            return "CPC cannot be calculated because all campaigns have zero clicks."

        best_campaign = valid_campaigns.loc[
            valid_campaigns["CPC"].idxmin()
        ]

        return (
            f"{best_campaign['campaign']} has the lowest CPC "
            f"of ₹{best_campaign['CPC']:.2f}."
        )

    if metric == "CPM":
        best_campaign = df.loc[df["CPM"].idxmin()]

        return (
            f"{best_campaign['campaign']} has the lowest CPM "
            f"of ₹{best_campaign['CPM']:.2f}."
        )


def get_campaign_details(df, campaign_name):

    campaign = df[
        df["campaign"].str.lower() == campaign_name.lower()
    ]

    if campaign.empty:
        return f"Campaign '{campaign_name}' was not found."

    campaign = campaign.iloc[0]

    return {
        "campaign": campaign["campaign"],
        "impressions": int(campaign["impressions"]),
        "clicks": int(campaign["clicks"]),
        "spend": float(campaign["spend"]),
        "CTR": round(float(campaign["CTR"]), 2),
        "CPC": (
            round(float(campaign["CPC"]), 2)
            if pd.notna(campaign["CPC"])
            else None
        ),
        "CPM": round(float(campaign["CPM"]), 2)
    }


def compare_campaigns(df, campaign1_name, campaign2_name):

    campaign1 = get_campaign_details(df, campaign1_name)
    campaign2 = get_campaign_details(df, campaign2_name)

    if isinstance(campaign1, str):
        return campaign1

    if isinstance(campaign2, str):
        return campaign2

    return {
        "Campaign 1": campaign1,
        "Campaign 2": campaign2,
        "CTR Difference": round(
            campaign1["CTR"] - campaign2["CTR"], 2
        ),
        "CPC Difference": (
            round(campaign1["CPC"] - campaign2["CPC"], 2)
            if campaign1["CPC"] is not None
            and campaign2["CPC"] is not None
            else None
        ),
        "CPM Difference": round(
            campaign1["CPM"] - campaign2["CPM"], 2
        )
    }


def get_campaign_recommendation(df):

    recommended_campaign = df.loc[df["CTR"].idxmax()]

    return {
        "recommended_campaign": recommended_campaign["campaign"],
        "reason": "Highest Click-Through Rate (CTR)",
        "CTR": round(float(recommended_campaign["CTR"]), 2),
        "CPC": (
            round(float(recommended_campaign["CPC"]), 2)
            if pd.notna(recommended_campaign["CPC"])
            else None
        ),
        "CPM": round(float(recommended_campaign["CPM"]), 2)
    }


def get_campaign_summary(df):

    return {
        "total_campaigns": len(df),
        "total_impressions": int(df["impressions"].sum()),
        "total_clicks": int(df["clicks"].sum()),
        "total_spend": round(float(df["spend"].sum()), 2),
        "average_CTR": round(float(df["CTR"].mean()), 2),
        "average_CPC": (
            round(float(df["CPC"].mean()), 2)
            if df["CPC"].notna().any()
            else None
        ),
        "average_CPM": round(float(df["CPM"].mean()), 2),
        "best_campaign_by_CTR": get_best_campaign(df)
    }
