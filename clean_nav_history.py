import pandas as pd

df = pd.read_csv("Data/02_nav_history.csv")

print("Original Shape:", df.shape)

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Sort by fund and date
df = df.sort_values(["amfi_code", "date"])

# Remove duplicates
df = df.drop_duplicates()

# Keep only positive NAV values
df = df[df["nav"] > 0]

print("\nCleaned Shape:", df.shape)

print("\nMissing NAV values:")
print(df["nav"].isnull().sum())

# Save cleaned file
df.to_csv("Data/nav_history_clean.csv", index=False)

print("\nNAV History Cleaned Successfully!")
