import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql://demand_user:password123@localhost:5432/product_demand_db"
)

products = pd.read_csv("data/raw/products.csv")
orders = pd.read_csv("data/raw/orders.csv")

products.to_sql("products", engine, if_exists="append", index=False)
orders.to_sql("orders", engine, if_exists="append", index=False)

print("Data loaded into PostgreSQL successfully")
