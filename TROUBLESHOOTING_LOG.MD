# 🛠️ Data Pipeline Troubleshooting Log (dbt Setup)

This log documents the errors encountered and fixed while integrating the dbt (data build tool) transformation layer into the Python-orchestrated pipeline.

## 1. Directory Not Found Error

| Detail | Description |
| :--- | :--- |
| **Error Message** | `/bin/sh: line 0: cd: my_pipeline_models: No such file or directory` |
| **Root Cause** | The dbt project folder (`my_pipeline_models`) was not created successfully before the `pipeline_runner.py` script attempted to change into it. |
| **Resolution** | Executed the dbt initialization command to create the necessary structure: `dbt init my_pipeline_models` |

## 2. Profile Not Found Error (Persistent)

| Detail | Description |
| :--- | :--- |
| **Error Message** | `Runtime Error: Could not find profile named 'my_pipeline_models'` |
| **Root Cause** | dbt could not find the `profiles.yml` file in the default location (`~/.dbt/`) due to virtual environment configuration or incorrect pathing from the orchestrator. |
| **Resolution** | **Copied** the correctly configured `profiles.yml` file into the **project root** and explicitly told dbt where to find it by updating `pipeline_runner.py` with the flag: `--profiles-dir ../` |

## 3. Data File Not Found Error (The Final Fix)

| Detail | Description |
| :--- | :--- |
| **Error Message** | `IO Error: No files found that match the pattern "..."` (Example: `"../raw/ecommerce_transactions.csv"`) |
| **Root Cause** | The SQL model was running from inside the `my_pipeline_models/` folder and could not locate the raw data file. The path was missing the crucial `data/` folder. |
| **Resolution** | **Corrected the path in the SQL model** (`my_pipeline_models/models/category_revenue_summary.sql`) to correctly navigate to the source file: `FROM '../data/raw/ecommerce_transactions.csv'` |

---