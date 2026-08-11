# Retail Bank Customer & Loan Analytics

A self-directed business analysis and business intelligence portfolio project by **Siphosethu Nomthandazo Nkala**, built to demonstrate SQL, data modelling, dashboard design, and business analysis documentation skills.

> **Note:** All data in this project is synthetic, generated to reflect realistic banking operations. "Thusong Bank" is a fictional company created for this project — no real organisation or personal data was used.

## What's in this project

| File | Description |
|---|---|
| `Business_Analysis_Report.docx` | Full business analysis report: stakeholder analysis, current-state (as-is) analysis, gap analysis, solution options, and requirements specification. |
| `schema.sql` | Relational database schema — four linked tables (Customers, Accounts, Loans, Transactions). |
| `analysis_queries.sql` | 10 business-focused SQL queries (default rate by loan type/province, top customers by balance, monthly transaction trends, risk banding, etc.). |
| `Bank_Analytics_Dashboard.xlsx` | Interactive Excel dashboard — KPI cards, summary tables, and charts, built entirely on live formulas (no hardcoded values) so it recalculates automatically when data changes. |
| `bank_analytics.db` | SQLite database containing the full dataset, ready to query. |
| `customers.csv` / `accounts.csv` / `loans.csv` / `transactions.csv` | Raw source data. |
| `generate_data.py` | Script used to generate the synthetic dataset. |

## Skills demonstrated

- **Business Analysis:** stakeholder analysis, current-state (as-is) analysis, gap analysis, requirements specification (functional and non-functional), solution options evaluation
- **SQL:** relational schema design, joins, aggregation, CASE-based segmentation, window-style banding
- **Business Intelligence / Excel:** live-formula dashboards, KPI design, chart selection, data validation
- **Documentation:** structured business analysis reporting

## How to explore it

1. Open `Bank_Analytics_Dashboard.xlsx` in Excel to see the interactive dashboard.
2. Open `bank_analytics.db` with any SQLite client (or `sqlite3 bank_analytics.db`) and run the queries in `analysis_queries.sql`.
3. Read `Business_Analysis_Report.docx` for the full business rationale behind the solution.

## Author

Siphosethu Nomthandazo Nkala
[LinkedIn](https://www.linkedin.com/in/siphosethu-nomthandazo-nkala-289893379) · siphonkala2001@gmail.com
