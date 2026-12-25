# Zippto Night Owl

## Night Operations & Unit Economics Analysis

**Project:** AccioJobs Round 2 - Data Analyst

## 1. Project Overview

Zippto is a 10-minute grocery delivery application.
This project evaluates midnight-to-4 AM operations
and a randomised free-delivery experiment.

## 2. Business Objective

Determine whether night operations and free delivery
generate sustainable business value.

## 3. Cities Covered

- Bengaluru
- Mumbai
- Gurugram
- Hyderabad

## 4. Key Findings

- Delivered orders since launch: 173,726
- Net GMV: Rs. 9.51 crore
- Night CM per order: -Rs. 21.54
- Day CM per order: Rs. 94.88
- Night repeat rate: 85.72%
- Free-delivery frequency lift: 14.85%
- Control CM per user: Rs. 316.49
- Free-delivery CM per user: Rs. 301.89

## 5. Tools and Technologies

- Python, Pandas and NumPy
- Jupyter Notebook
- Plotly and Streamlit
- ReportLab
- Statistical testing and bootstrap analysis

## 6. Project Structure

- dashboard/app.py
- data/cleaned/dashboard_orders.csv.gz
- data/cleaned/experiment_margin.csv
- data/cleaned/weekly_experiment.csv
- notebooks/Zippto_Night_Owl_Analysis.ipynb
- reports/CFO_memo.md
- reports/CFO_Memo.pdf
- reports/Final_Analytical_Report.md
- reports/Final_Analytical_Report.pdf

## 7. Run the Dashboard

Install dependencies:

pip install streamlit pandas numpy plotly

Run from the project root:

python -m streamlit run dashboard/app.py

Open http://localhost:8501

## 8. Dashboard Features

- Business KPI overview
- Hourly demand analysis
- City-wise unit economics
- Weekly performance trends
- Experiment profitability
- Interactive filters
- Order-level search

## 9. AI Assistance Disclosure

AI assistance was used for selected coding, debugging
and interpretation tasks. Generated code and conclusions
were checked against executed notebook outputs and
business definitions. An actual cost-allocation mistake
and its correction are documented in the final report.

## 10. Recommendation

Do not continue the blanket free-delivery offer in its
current form. Explore targeted experiments with
contribution-margin guardrails.

Note: Raw source data is excluded from this repository.