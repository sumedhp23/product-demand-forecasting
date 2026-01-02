import pandas as pd

orders = pd.read_csv("data/raw/orders.csv")

total_demand = orders.groupby("product_id")["quantity"].sum().reset_index()

inventory = pd.DataFrame({
    "product_id": total_demand["product_id"],
    "stock_level": 500,
    "reorder_level": 300
})

inventory["inventory_gap"] = inventory["stock_level"] - total_demand["quantity"]

inventory.to_csv(
    "data/processed/inventory_risk.csv",
    index=False
)

print("Inventory analysis completed")
