import pandas as pd

files = [
    "Data/02_nav_history.csv",
    "Data/07_scheme_performance.csv",
    "Data/08_investor_transactions.csv"
]

for file in files:
    print("\n" + "="*60)
    print(file)
    print("="*60)

    df = pd.read_csv(file)

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 Rows:")
    print(df.head())
    