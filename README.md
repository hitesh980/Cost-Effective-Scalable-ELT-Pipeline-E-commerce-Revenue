# 🚀 Cost-Effective & Scalable ELT Pipeline: E-commerce Revenue Analysis

This is an individual project demonstrating a scalable and cost-aware ELT (Extract, Load, Transform) data pipeline. It is built using a hybrid architecture that leverages PySpark for initial processing and dbt for modeling, reflecting best practices for production-grade data engineering.

## 🎯 Project Goal

To build a fully automated pipeline capable of processing raw data, performing complex aggregation using a distributed computing framework (Spark), and delivering clean, modeled data via an accessible web dashboard, all while minimizing infrastructure costs.

## 🏗️ Architecture and Technologies

| Layer | Technology | Purpose in Project |
| :--- | :--- | :--- |
| Orchestration | Python (`subprocess`) | Manages the sequential execution of all pipeline steps and handles environment-specific setup/cleanup. |

| Data Generation (E) | Python (`pandas`, `Faker`) | Generates 10,000 synthetic e-commerce transactions into a raw CSV file. |
| Initial Processing | PySpark / SparkSQL | Demonstrates ability to use distributed computing for scalable, performant ETL (though replaced by dbt/DuckDB for final modeling simplicity). |
| Data Warehouse (L) | DuckDB | Used as the high-performance, serverless analytical database to read the raw CSV and store the modeled tables. |
| Transformation (T) | dbt (data build tool) | Defines, manages, and executes the final SQL modeling logic, creating a clean `category_revenue_summary` table for analysis. |
| Visualization | Streamlit (`plotly`) | Connects directly to the final DuckDB data model and provides an interactive, zero-setup web dashboard for consuming results. |

## ⚙️ How to Run the Project

### Prerequisites

1.  Python 3.8+ and pip
2.  All required packages installed via `requirements.txt`.
3.  dbt profile configured to point to DuckDB.

### Full Pipeline Execution

1.  Environment Setup: Ensure all project dependencies are installed from the file:
    ```bash
    pip install -r requirements.txt
    ```

2.  Run the Pipeline: Execute the main orchestration script to generate data and build the final dbt models:
    ```bash
    python pipeline_runner.py
    ```
    Output: Creates `data/raw/ecommerce_transactions.csv` and the final `dbt_local.duckdb` file.

3.  Launch the Dashboard: Start the Streamlit application to visualize the results:
    ```bash
    streamlit run dashboard_app.py
    ```
    Output: Opens an interactive revenue dashboard in your web browser.

---

## 📝 Troubleshooting & Documentation

* Refer to the `TROUBLESHOOTING_LOG.md` file for common errors related to dbt profile pathing and file access, demonstrating best practices for documentation and maintenance.