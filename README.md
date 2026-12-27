# Zippto Night Owl

## Night Operations & Unit Economics Analysis

**Project:** AccioJobs Round 2 – Data Analyst Build

## 1. Project Overview

Zippto is a 10-minute grocery delivery application. This project evaluates its midnight-to-4 AM operations across four cities and analyses the impact of a randomised free-delivery experiment conducted over an eight-week period.

The analysis focuses on demand, customer behaviour, delivery performance, contribution margin and experiment profitability.

## 2. Business Objective

Determine whether night operations generate sustainable business value and whether offering free delivery improves customer engagement without negatively affecting contribution margin.

## 3. Cities Covered

- Bengaluru
- Mumbai
- Gurugram
- Hyderabad

## 4. Key Findings

### Overall Business Performance

- Delivered orders during the launch period: **173,726**
- Night order share: **16.89%**
- Night contribution margin per order: **-₹21.54**
- Day contribution margin per order: **₹94.88**
- Night average order value: **₹475.08**
- Day average order value: **₹575.30**
- Night repeat customer rate: **85.72%**

### Free-Delivery Experiment

- Night orders per assigned user increased by **14.85%** in the free-delivery group.
- Conversion improvement was not statistically significant.
- AOV difference was not statistically significant.
- Control night contribution margin per assigned user: **-₹7.19**
- Free-delivery night contribution margin per assigned user: **-₹26.76**
- Free delivery reduced contribution margin by approximately **₹19.58 per assigned user** compared with control.

The results indicate higher order frequency but weaker contribution-margin performance under free delivery.

## 5. Tools and Technologies

- Python
- Pandas and NumPy
- Jupyter Notebook
- Plotly and ipywidgets
- Statistical hypothesis testing
- Bootstrap confidence intervals
- Experiment and cohort analysis

## 6. Project Structure

```text
zippto-night-owl/
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── cleaned/
│       ├── dashboard_orders.csv.gz
│       ├── experiment_margin.csv
│       └── weekly_experiment.csv
│
├── notebooks/
│   └── Zippto_Night_Owl_Analysis.ipynb
│
├── reports/
│   ├── CFO_memo.md
│   ├── CFO_Memo.pdf
│   ├── Final_Analytical_Report.md
│   └── Final_Analytical_Report.pdf
│
└── README.md
```

## 7. Run the Dashboard

Install the required dependencies:

```bash
pip install streamlit pandas numpy plotly
```

Run the dashboard from the project root:

```bash
python -m streamlit run dashboard/app.py
```

Open the local dashboard at:

`http://localhost:8501`

## 8. Dashboard Features

- Business KPI overview
- Hourly demand analysis
- City-wise unit economics
- Weekly performance trends
- Experiment profitability analysis
- Interactive city, time-period and experiment filters
- Order-level search

## 9. AI Assistance Disclosure

AI assistance was used for selected coding, debugging, statistical analysis suggestions and interpretation support.

All important calculations and conclusions were checked against executed notebook outputs and the project's business definitions. Human review was applied to data-cleaning decisions, cost allocation, experiment interpretation and final business recommendations.

An actual cost-allocation mistake and its correction are documented in the final analytical report.

## 10. Business Recommendation

Avoid continuing the blanket free-delivery offer in its current form.

Although free delivery increased night order frequency, it also resulted in significantly lower contribution margin per assigned user. Further targeted experiments should be conducted with clear contribution-margin guardrails before expanding the offer.

## 11. Data Availability

Raw source data is excluded from this repository. The project uses cleaned analytical outputs for dashboard functionality and reproducibility.
