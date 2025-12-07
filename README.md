# AI-Powered Charity Donations Impact Analytics Platform

This project is an end-to-end, AI-enabled, industry-style data engineering project built using:

- **Python** for ingestion & transformations
- **dbt Core + DuckDB** for analytics modeling and lineage
- **scikit-learn** for recurring donor prediction
- **Streamlit** for a dark-mode analytics dashboard

## High-Level Flow

1. Ingest raw CSVs for donors, donations, campaigns, beneficiaries
2. Use dbt to build staging models and analytics marts (dim_donor, fact_donation, fact_impact)
3. Train a simple ML model to estimate recurring donor probability
4. Expose insights via a Streamlit dark-mode dashboard reading from DuckDB

## Quickstart (High Level)

1. Create a virtual environment and install `requirements.txt`
2. Configure a dbt profile named `charity_dbt` for the DuckDB adapter
3. From `churn_dbt/`, run:
   - `dbt seed`
   - `dbt run`
4. From project root, run:
   - `streamlit run app/streamlit_app.py`

A detailed step-by-step execution (Prompt B) can be followed in ChatGPT.
