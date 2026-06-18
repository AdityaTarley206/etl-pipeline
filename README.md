# Data Warehouse ETL Pipeline

## Objective
To build an end-to-end Extract, Transform, Load (ETL) pipeline that integrates disparate data sources (CSV, JSON files, and API responses) into a centralized SQLite Data Warehouse utilizing a dimensional Star Schema model.

## Methodology
1. **Extract:** Developed a Python script to ingest unstructured and semi-structured data from multiple sources: Employee records (CSV), Department structures (JSON), and Performance Reviews (simulated JSON API response).
2. **Transform:** Leveraged Pandas in a Jupyter Notebook to clean the data. Handled string-to-integer casting errors, imputed missing numerical values with medians, and joined tables to construct dimension and fact tables, including generating Surrogate Keys.
3. **Load:** Loaded the transformed DataFrames into a local SQLite Database (`DataWarehouse.db`) formatted as a Star Schema.
4. **Analysis:** Wrote SQL queries to interrogate the Data Warehouse, calculating metrics such as Average Salary and Performance by Department.

## Files
- `source1_employees.csv`, `source2_departments.json`, `source3_reviews_api.json`: Raw source files.
- `ETL_Pipeline.ipynb`: The Jupyter Notebook containing the ETL logic.
- `dimensional_model.sql`: The Star Schema design and subsequent analytical queries.
- `DataWarehouse.db`: The final output SQLite database.
