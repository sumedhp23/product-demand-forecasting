# Product Demand Forecasting & Inventory Intelligence System

## Overview
This project is an end-to-end data engineering and analytics system designed to forecast product demand and analyze inventory risk for a retail paint and hardware business model.

The system uses synthetically generated data inspired by real-world retail workflows to ensure data confidentiality while preserving realistic demand behavior. It demonstrates the complete data lifecycle — from data generation and storage to analytics, forecasting, API exposure, and business dashboards.

---

## System Architecture

Synthetic Data  
→ Python ETL  
→ PostgreSQL (Source of Truth)  
→ SQL Analytics  
→ ML Forecasting  
→ FastAPI (Backend APIs)  
→ Tableau (Business Dashboards)

Each layer has a clearly defined responsibility and mirrors real-world data platforms.

---

## Tech Stack

- **Programming:** Python  
- **Data Engineering:** PostgreSQL, SQL, SQLAlchemy  
- **Analytics & ML:** Pandas, NumPy, Scikit-learn  
- **Backend:** FastAPI  
- **Visualization:** Tableau Public  
- **Data Generation:** Faker  
- **Version Control:** Git & GitHub  

---

## Dataset
The dataset is synthetically generated using Python to simulate realistic retail demand patterns across:
- Industrial paints
- Commercial paints
- Artistic paints
- Hardware and accessories

No proprietary or confidential company data is used.

---

## Data Pipeline

1. Generate synthetic product and order data  
2. Load structured data into PostgreSQL  
3. Perform SQL-based aggregations and analytics  
4. Train a regression-based demand forecasting model  
5. Expose analytics through FastAPI endpoints  
6. Visualize insights using Tableau dashboards  

---

## Demand Forecasting
A regression-based forecasting model is trained on historical demand using time-based features. Model performance is evaluated using **Mean Absolute Error (MAE)**, allowing forecast accuracy to be interpreted in business units.

---

## API Endpoints (FastAPI)

- `/` — Health check  
- `/demand-by-category` — Aggregated demand by product category  
- `/daily-demand` — Time-series demand data  

FastAPI also provides interactive Swagger documentation at `/docs`.

---

## Dashboards
Interactive Tableau dashboards visualize:
- Total demand by product category
- Daily demand trends over time
- Inventory-related insights

These dashboards enable business-friendly, data-driven decision-making.

---

## How to Run the Project

```bash
# Activate virtual environment
source venv/bin/activate

# Generate synthetic data
python src/generate_data.py

# Load data into PostgreSQL
python src/load_to_postgres.py

# Run inventory analysis
python src/inventory_analysis.py

# Run ML demand forecasting
python src/ml_forecast.py

# Start FastAPI backend
uvicorn src.api:app --reload
```

---

## Links

- Live Tableau Dashboard: https://public.tableau.com/app/profile/sumedh.patil3457/viz/ProductDemandForecastingDashboard/Dashboard1?publish=yes
