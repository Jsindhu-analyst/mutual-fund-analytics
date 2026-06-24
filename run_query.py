


import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

query = """
SELECT amfi_code,
       MAX(nav)
FROM fact_nav
GROUP BY amfi_code
ORDER BY MAX(nav) DESC
LIMIT 5;
"""

result = pd.read_sql(query, engine)
print(result)