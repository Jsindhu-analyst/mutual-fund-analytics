import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

query = """
SELECT
    payment_mode,
    COUNT(*) AS total_count
FROM fact_transactions
GROUP BY payment_mode
ORDER BY total_count DESC;
"""

result = pd.read_sql(query, engine)

print(result)