import pandas as pd

df = pd.read_csv("Data/07_scheme_performance.csv")

print("Original Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nColumns:")
print(df.columns.tolist())

# Remove duplicates
df = df.drop_duplicates()

print("\nCleaned Shape:", df.shape)

df.to_csv("Data/scheme_performance_clean.csv", index=False)

print("\nScheme Performance Cleaned Successfully!")