import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql://demand_user:password123@localhost:5432/product_demand_db"
)

query = """
SELECT
    category,
    SUM(quantity) AS total_units_sold
FROM orders o
JOIN products p
ON o.product_id = p.product_id
GROUP BY category
ORDER BY total_units_sold DESC;
"""

df = pd.read_sql(query, engine)
print(df)
