from fastapi import FastAPI
from sqlalchemy import create_engine
import pandas as pd

app = FastAPI()

# PostgreSQL connection
engine = create_engine(
    "postgresql://demand_user:password123@localhost:5432/product_demand_db"
)

@app.get("/")
def home():
    return {"message": "Product Demand Forecasting API is running"}

@app.get("/demand-by-category")
def demand_by_category():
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
    return df.to_dict(orient="records")

@app.get("/daily-demand")
def daily_demand():
    query = """
    SELECT
        order_date,
        SUM(quantity) AS daily_demand
    FROM orders
    GROUP BY order_date
    ORDER BY order_date;
    """
    df = pd.read_sql(query, engine)
    return df.to_dict(orient="records")
