# Credit Card Default Prediction & Portfolio Risk Optimization

**HDFC BANK — Credit Risk Intelligence** (Internship Project Demo)

> **Data Disclaimer:** Uses the public **UCI Default of Credit Card Clients (Taiwan)** dataset (30,000 anonymized records) for academic/internship demonstration — **NOT actual HDFC Bank customer data**.

---

## Project Structure

```text
credit card defualt/
├── app.py                        # Main Streamlit entry point (8-page navigation)
├── app/
│   └── dashboard.py              # Backward-compatible wrapper -> app.py
├── backup/
│   └── dashboard_backup.py       # Backup of original dashboard before redesign
├── assets/
│   └── style.css                 # Enterprise banking UI theme (navy sidebar, blue header)
├── .streamlit/
│   └── config.toml               # Theme settings (hides duplicate auto-nav)
├── components/
│   ├── data_access.py            # Cached SQLite, CSV, model & report loaders
│   ├── sidebar.py                # Fixed navy HDFC BANK navigation sidebar
│   ├── header.py                 # Executive gradient header, KPI cards & panel helpers
│   └── charts.py                 # Reusable Plotly visual builders
├── views/
│   ├── dashboard.py              # 1. Dashboard Overview
│   ├── prediction.py             # 2. Default Prediction (Existing ID + Manual)
│   ├── customer_analysis.py      # 3. Customer Analysis
│   ├── risk_analysis.py          # 4. Risk Analysis & Threshold Optimizer
│   ├── sql_analytics.py          # 5. SQL Analytics Explorer
│   ├── model_performance.py      # 6. Model Performance & Feature Importance
│   ├── reports.py                # 7. Reports & Downloads (CSV / JSON)
│   └── about.py                  # 8. About Project & Workflow
├── src/                          # Existing data, feature, SQL, ML & optimizer backend
├── sql/                          # Normalized schema.sql & analysis_queries.sql
├── data/                         # UCI dataset CSV & SQLite database (credit_risk.db)
├── models/                       # Trained XGBoost model & metadata bundle
├── reports/                      # Saved JSON metrics, CSV exports & PNG figures
├── tests/                        # Automated pytest suite
└── run_pipeline.py               # End-to-end training & ETL pipeline
```

---

## How to Run

### Launch the Redesigned Dashboard
```powershell
streamlit run app.py
```
*(Or use `streamlit run app/dashboard.py` — both open the redesigned application.)*

### Re-run the ML & SQL Pipeline (optional — already built)
```powershell
python run_pipeline.py
```

### Run Automated Tests
```powershell
python -m pytest -v
```
