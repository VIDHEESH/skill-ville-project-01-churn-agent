import pandas as pd

df = pd.read_csv("data/telecom_tariff_churn.csv")
df["is_over_limit"] = (df["data_usage_gb"] > df["data_limit_gb"]).astype(int)

def recommend_plan(row):
    if row["current_plan"] == "Basic_10GB" and row["data_usage_gb"] > 10:
        return "Upgrade -> Standard_30GB"
    if row["current_plan"] == "Standard_30GB" and row["data_usage_gb"] > 30:
        return "Upgrade -> Unlimited_Pro"
    return "Keep Current Plan"

df["recommended_action"] = df.apply(recommend_plan, axis=1)

print("=== Telecom Churn Summary by Tariff Plan ===")
print(df.groupby("current_plan").agg(
    customers=("customer_id", "count"),
    avg_bill_usd=("monthly_bill_usd", "mean"),
    avg_overages=("overage_count_90d", "mean"),
    churn_rate_pct=("churned", lambda s: round(s.mean() * 100, 1)),
).round(2).reset_index().to_string(index=False))

print("\n=== Tariff Plan Upgrade Recommendations (Over-Limit) ===")
print(df[df["is_over_limit"] == 1][
    ["customer_id", "current_plan", "data_usage_gb", "overage_count_90d", "churned", "recommended_action"]
].to_string(index=False))
