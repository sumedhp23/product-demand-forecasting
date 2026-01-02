import pandas as pd
import matplotlib.pyplot as plt

orders = pd.read_csv(
    "data/raw/orders.csv",
    parse_dates=["order_date"]
)

daily_demand = orders.groupby("order_date")["quantity"].sum()

forecast = daily_demand.rolling(window=30).mean()

plt.figure(figsize=(10, 5))
plt.plot(daily_demand, label="Actual Demand")
plt.plot(forecast, label="30-Day Moving Average")
plt.legend()
plt.title("Product Demand Forecast")
plt.show()
