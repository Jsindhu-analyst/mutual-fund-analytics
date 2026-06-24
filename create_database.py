import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

nav = pd.read_csv("Data/nav_history_clean.csv")
investor = pd.read_csv("Data/investor_transactions_clean.csv")
performance = pd.read_csv("Data/scheme_performance_clean.csv")

nav.to_sql("fact_nav", engine, if_exists="replace", index=False)
investor.to_sql("fact_transactions", engine, if_exists="replace", index=False)
performance.to_sql("fact_performance", engine, if_exists="replace", index=False)

print("Database Created Successfully!")
