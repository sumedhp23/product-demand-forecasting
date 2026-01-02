import pandas as pd
import numpy as np
from sqlalchemy import create_engine
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
import matplotlib.pyplot as plt

# Connect to PostgreSQL
engine = create_engine(
    "postgresql://demand_user:password123@localhost:5432/product_demand_db"
)

# Load data
query = """
SELECT order_date, SUM(quantity) AS daily_demand
FROM orders
GROUP BY order_date
ORDER BY order_date;
"""

df = pd.read_sql(query, engine)
df["order_date"] = pd.to_datetime(df["order_date"])

# Feature engineering
df["day_number"] = np.arange(len(df))

# Train-test split
train_size = int(len(df) * 0.8)
train = df.iloc[:train_size]
test = df.iloc[train_size:]

X_train = train[["day_number"]]
y_train = train["daily_demand"]

X_test = test[["day_number"]]
y_test = test["daily_demand"]

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate
mae = mean_absolute_error(y_test, predictions)
print(f"Mean Absolute Error: {mae:.2f}")

# Plot
plt.figure(figsize=(10,5))
plt.plot(df["order_date"], df["daily_demand"], label="Actual")
plt.plot(test["order_date"], predictions, label="Forecast", linestyle="--")
plt.legend()
plt.title("ML-Based Demand Forecast")
plt.show()
