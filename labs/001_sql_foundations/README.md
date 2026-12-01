# LAB-001 — SQL foundations

Use a small synthetic music store database before moving to Chinook.

## Setup
From the repository root run `python labs/001_sql_foundations/setup.py`. Open the generated store.sqlite3 with any SQLite client, or Python's sqlite3 module.

## Tasks
1. Inspect tables and identify primary and foreign keys.
2. List Canadian customers, sorted by name.
3. Calculate total sales by country using JOIN and GROUP BY. Define sales as quantity times unit price.
4. Include customers without purchases using LEFT JOIN; explain NULL handling.
5. Use Python sqlite3 to execute your query and export JSON with schema_version, lab_id, dataset, provenance and rows (country, revenue).

Write SQL in queries.sql and Python in analysis.py. Do not edit the fixture to make results match. Explain why joins do not duplicate sales. Optional: rank customers by spend.
Acceptance: correct results including customers with no purchases, deterministic ordering, no hard-coded totals, parameterized filters, and a short explanation. Automated solution checks will be added before formal assessment.
