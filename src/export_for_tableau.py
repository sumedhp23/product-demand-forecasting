import pandas as pd
from sqlalchemy import create_engine

# Connect to PostgreSQL
engine = create_engine(
    "postgresql://demand_user:password123@localhost:5432/product_demand_db"
)

# 1. Demand by category
query_category = """
SELECT
    p.category,
    SUM(o.quantity) AS total_units_sold
FROM orders o
JOIN products p
ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY total_units_sold DESC;
"""

# 2. Daily demand trend
query_daily = """
SELECT
    order_date,
    SUM(quantity) AS daily_demand
FROM orders
GROUP BY order_date
ORDER BY order_date;
"""

category_df = pd.read_sql(query_category, engine)
daily_df = pd.read_sql(query_daily, engine)

# Save for Tableau
category_df.to_csv("data/processed/demand_by_category.csv", index=False)
daily_df.to_csv("data/processed/daily_demand.csv", index=False)

print("Tableau CSV files generated successfully")
