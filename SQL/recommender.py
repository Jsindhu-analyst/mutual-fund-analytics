import pandas as pd

# Load scheme performance data
funds = pd.read_csv("../Data/07_scheme_performance.csv")

risk = input("Enter Risk Appetite (Low / Moderate / High): ")

if risk.lower() == "low":
    recommendation = funds.sort_values(
        by=["risk_grade", "sharpe_ratio"],
        ascending=[True, False]
    ).head(3)

elif risk.lower() == "moderate":
    recommendation = funds.sort_values(
        by="sharpe_ratio",
        ascending=False
    ).head(3)

elif risk.lower() == "high":
    recommendation = funds.sort_values(
        by="return_5yr_pct",
        ascending=False
    ).head(3)

else:
    print("Invalid Risk Level")
    exit()

print(recommendation[[
    "scheme_name",
    "risk_grade",
    "sharpe_ratio",
    "return_5yr_pct"
]])

funds = pd.read_csv("Data/07_scheme_performance.csv")