import pandas as pd

df = pd.read_csv("Data/08_investor_transactions.csv")

print("Original Shape:", df.shape)

# Convert transaction_date to proper date format
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# Remove duplicate rows
df = df.drop_duplicates()

# Keep only positive transaction amounts
df = df[df["amount_inr"] > 0]

print("\nTransaction Types:")
print(df["transaction_type"].unique())

print("\nKYC Status:")
print(df["kyc_status"].unique())

print("\nCleaned Shape:", df.shape)

df.to_csv("Data/investor_transactions_clean.csv", index=False)

print("\nInvestor Transactions Cleaned Successfully!")
