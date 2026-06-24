
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

query = """
SELECT COUNT(*) AS total_transactions
FROM fact_transactions;
"""

result = pd.read_sql(query, engine)
print(result)


import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

query = """
SELECT transaction_type,
       COUNT(*) AS total_count
FROM fact_transactions
GROUP BY transaction_type;
"""

result = pd.read_sql(query, engine)
print(result)

import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

query = """
SELECT state,
       COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC
LIMIT 10;
"""

result = pd.read_sql(query, engine)
print(result)




import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

query = """
SELECT scheme_name,
       aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;
"""

result = pd.read_sql(query, engine)
print(result)




import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

query = """
SELECT kyc_status,
       COUNT(*) AS total_count
FROM fact_transactions
GROUP BY kyc_status;
"""

result = pd.read_sql(query, engine)
print(result)




import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

query = """
SELECT scheme_name,
       aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;
"""

result = pd.read_sql(query, engine)
print(result)




import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

query = """
SELECT scheme_name,
       return_5yr_pct
FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 5;
"""

result = pd.read_sql(query, engine)
print(result)




import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

query = """
SELECT AVG(expense_ratio_pct)
FROM fact_performance;
"""

result = pd.read_sql(query, engine)
print(result)

