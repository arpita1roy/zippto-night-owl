# ZIPPTO NIGHT OWL
## Data Analysis, Night Operations and Experiment Evaluation

**Project:** AccioJobs Round 2 – Data Analyst  
**Analysis period:** 16 weeks  
**Launch date:** 28 September 2026  
**Timezone:** Indian Standard Time (IST)

---

# 1. Executive Summary

Zippto introduced midnight-to-4 AM grocery delivery in four cities
and randomly waived delivery fees for half of the assigned users.

The objective of this analysis was to determine whether night
operations and the free-delivery experiment created sustainable
business value.

The analysis found that night operations were contribution-negative.
Night orders generated a contribution margin of -₹21.54 per delivered
order, compared with +₹94.88 during the day.

Free delivery increased night-order frequency by 14.85% per assigned
user. However, fully allocated contribution margin per assigned user
was lower in the treatment group by ₹14.59.

**Overall recommendation:** Do not continue the blanket free-delivery
offer in its current form. Evaluate targeted alternatives with
contribution-margin guardrails.

---

# 2. Data and Methodology

The supplied dataset contained approximately 340,000 order records
and supporting customer, store, rider, experiment and cost information.

The analysis used the following definitions:

- Night orders: orders placed from 00:00 to before 04:00 IST.
- Day orders: orders outside the midnight-to-4 AM window.
- Launch period: 28 September 2026 onwards.
- Order analysis: cleaned and delivered orders.
- Refunds: separate negative transaction rows linked to original
  orders, not additional orders.
- Net GMV: GMV after deducting refunded GMV.
- Net revenue: 22% of (GMV minus discount), plus delivery fee.
- Contribution margin: net revenue less rider cost, packaging cost
  and allocated night-store cost.

All timestamps were standardised to IST. Duplicate records,
test orders and city spelling variations were handled before
business analysis.

---

# 3. M1 – Data Quality and Cleaning

## 3.1 Duplicate orders

- Raw order rows: 340,249.
- Unique order IDs before deduplication: 336,547.
- Duplicate rows removed: 3,702.

Repeated order IDs were compared after timestamp and city
normalisation. Business fields matched, so one record was retained
for each order ID.

## 3.2 Test orders

- Test orders removed: 900.
- Delivered test orders: 870.
- Cancelled test orders: 30.

## 3.3 Timestamp standardisation

- Raw rows containing UTC timestamps: 102,224.
- UTC timestamps were converted to IST.
- Existing local timestamps were treated as IST.

## 3.4 City standardisation

City spelling variants were mapped to four standard labels:

- Bengaluru
- Mumbai
- Gurugram
- Hyderabad

## 3.5 Final cleaned dataset

After duplicate and test-order removal:

- Cleaned non-test rows: 335,647.
- Delivered rows: 316,981.
- Refunded rows: 10,005.
- Cancelled rows: 8,661.

All 10,005 refund rows were linked to original delivered orders.
Refund transactions were kept separate from order counts.

---

# 4. M2 – Unit Economics

Night operations require additional fixed store costs.

## 4.1 Night-store fixed costs

- Night-enabled stores: 16.
- Nights: 56.
- Store-night combinations: 896.
- Cost per store per night: ₹2,300.
- Total fixed night-store cost: ₹20,60,800.

The fixed cost was allocated across all placed night orders,
including cancelled orders.

Total allocation reconciliation:

- Delivered-order allocation: ₹19,77,824.88.
- Cancelled-order allocation: ₹82,975.12.
- Total allocation: ₹20,60,800.
- Reconciliation difference: ₹0.

## 4.2 Contribution margin by hour band

| Metric | Day | Night |
|---|---:|---:|
| Delivered orders | 144,383 | 29,343 |
| Average net revenue | ₹136.69 | ₹110.87 |
| Rider cost | ₹34.81 | ₹58.00 |
| Packaging cost | ₹7.00 | ₹7.00 |
| Average store cost | ₹0.00 | ₹67.40 |
| CM per delivered order | ₹94.88 | -₹21.54 |
| Total contribution margin | ₹1,36,99,481.55 | -₹6,31,917.93 |

Night orders are contribution-negative, while Day orders are
contribution-positive.

## 4.3 City-level night economics

| City | Night CM per order |
|---|---:|
| Bengaluru | -₹2.51 |
| Mumbai | -₹10.02 |
| Gurugram | -₹49.43 |
| Hyderabad | -₹50.93 |

Hyderabad has the worst night contribution margin per order.
Gurugram has the largest total night contribution loss.

---

# 5. M3 – Answers to the 12 Business Questions

## Q1. How many delivered orders are there after cleaning?

316,981 delivered orders across the cleaned dataset.

Since the launch date, there were 173,726 delivered orders.

## Q2. What is net GMV by city since launch?

| Rank | City | Net GMV |
|---|---|---:|
| 1 | Bengaluru | ₹3,21,23,771.74 |
| 2 | Mumbai | ₹2,91,64,027.49 |
| 3 | Gurugram | ₹1,70,17,372.66 |
| 4 | Hyderabad | ₹1,68,15,852.52 |

Total net GMV: ₹9,51,21,024.41.

## Q3. What share of delivered orders are night orders?

Night delivered orders: 29,343.

Night share: **16.89%** of launch-period delivered orders.

## Q4. What is AOV for Night versus Day?

- Night AOV: ₹475.08.
- Day AOV: ₹575.30.
- Difference: -₹100.22, or approximately -17.42%.

## Q5. What is the on-time delivery rate?

- Night: 80.31%.
- Day: 66.58%.
- Difference: +13.73 percentage points for Night.

## Q6. What is contribution margin per delivered order?

- Night: -₹21.54.
- Day: +₹94.88.

## Q7. Which city has the worst night contribution margin?

Hyderabad has the lowest night contribution margin per delivered
order at -₹50.93.

Gurugram has the largest total night contribution loss.

## Q8. What is the night repeat rate?

- Customers with at least one night order: 8,968.
- Customers with two or more night orders: 7,687.
- Night repeat rate: **85.72%**.

## Q9. What is the refund rate by time band?

Refunded GMV as a percentage of original GMV:

- Day: 1.81%.
- Night: 2.72%.
- Night refund rate is higher by 0.91 percentage points.

## Q10. How many duplicate order rows were removed?

3,702 duplicate rows.

## Q11. How many raw rows contained UTC timestamps?

102,224 raw rows.

## Q12. What was the experiment's impact on night-order frequency?

- Control: 0.650 night orders per assigned user.
- Free delivery: 0.747 night orders per assigned user.
- Relative lift: +14.85%.

The increase in frequency was statistically significant.

---

# 6. M4 – Experiment Analysis

## 6.1 Experiment group sizes

- Control: 20,902 assigned users.
- Free delivery: 21,098 assigned users.

City randomisation balance was satisfactory
(chi-square p = 0.492489).

Signup-date balance showed a statistically significant difference
(p = 0.008847), so adjusted results were also examined.

## 6.2 Night conversion

- Control: 21.175%.
- Free delivery: 21.528%.
- Absolute difference: +0.353 percentage points.
- Relative difference: approximately +1.67%.
- p = 0.377279.

The conversion difference was not statistically significant.

## 6.3 Night-order frequency

- Control: 0.6501.
- Free delivery: 0.7467.
- Relative lift: +14.85%.
- Bootstrap 95% CI for absolute difference:
  0.0666 to 0.1259.

The increase was statistically significant.

## 6.4 Average order value

- Control AOV: ₹474.54.
- Free-delivery AOV: ₹475.54.
- Difference: approximately ₹0.99.

The customer-level bootstrap confidence interval was
approximately -₹4.24 to +₹6.27.

The AOV difference was not statistically significant.
This is a conditional comparison among converting users.

## 6.5 Contribution margin

Before cancelled-order fixed-cost allocation:

- Control CM per assigned user: ₹318.25.
- Free-delivery CM per assigned user: ₹304.08.

After including cancelled-order store-cost allocation:

- Control fully allocated CM per assigned user: ₹316.49.
- Free-delivery fully allocated CM per assigned user: ₹301.89.
- Treatment difference: -₹14.59.
- Bootstrap 95% CI: -₹20.84 to -₹8.42.

The treatment group generated lower fully allocated
contribution margin per assigned user.

## 6.6 Novelty-effect assessment

Weekly treatment lift declined over the observation period.

The weekly interaction model estimated a treatment-rate-ratio
change of approximately -3.58% per week
(p < 0.001).

This supports a fading treatment response, but does not establish
novelty as the causal mechanism.

---

# 7. M5 – Dashboard

An interactive Streamlit dashboard was developed.

It includes:

- Delivered orders, net GMV and AOV.
- Contribution margin per delivered order.
- On-time delivery and repeat customer rate.
- Hourly demand analysis.
- City-wise Day versus Night unit economics.
- Weekly Day and Night performance.
- Experiment profitability.
- Weekly experiment response.
- Order-level search.

Interactive filters:

- City.
- Week.
- Hour band.
- Experiment group.

Dashboard KPI values and key filter outputs were checked against
the notebook analysis.

---

# 8. M6 – CFO Recommendation

The blanket free-delivery policy should not continue in its
current form.

Although free delivery increased night-order frequency by 14.85%,
the treatment group produced ₹14.59 less fully allocated
contribution margin per assigned user.

Recommended actions:

1. Stop the blanket free-delivery offer.
2. Investigate city-specific night economics.
3. Explore targeted customer incentives.
4. Set contribution-margin guardrails for future pilots.
5. Evaluate retention and incremental profit together.

The detailed one-page CFO memo is provided separately.

---

# 9. M7 – AI Judgment and Verification

AI assistance was used to support:

- Python code drafting and debugging.
- Data-cleaning logic review.
- Statistical analysis interpretation.
- Dashboard development.
- Business insight and report drafting.

AI-generated code and interpretations were not accepted blindly.
They were checked through notebook execution, output inspection,
reconciliation and comparison with independently calculated results.

## Actual mistake identified and corrected

During an early contribution-margin calculation, AI incorrectly
allocated night-store fixed costs to Day orders.

The resulting output was reviewed, the allocation logic was
corrected so that Day orders received zero night-store cost,
and the revised totals were reconciled against the full
₹20,60,800 fixed night-store cost.

This illustrates why AI-generated analytical logic must be
validated against business definitions and source data.

Other debugging issues, including incorrect column references,
were resolved by inspecting the actual dataset schemas and
correcting the code.

---

# 10. Limitations and Interpretation

- The analysis covers the supplied 16-week observation period.
- A statistically significant frequency increase does not
  automatically imply profitable incremental demand.
- Night conversion and AOV differences were not statistically
  significant.
- Signup-date imbalance makes adjusted experiment analysis important.
- A declining weekly treatment response does not prove novelty
  as the underlying mechanism.
- Contribution margin is not the same as total company profit;
  the supplied cost model determines which costs are included.

---

# 11. Final Conclusion

Zippto's night operations show strong on-time delivery and
repeat behaviour, but these metrics do not compensate for
negative night contribution margin.

Free delivery increased night-order frequency, but the
additional activity did not produce better fully allocated
contribution margin per assigned user.

The evidence therefore does not support continuing the
current blanket free-delivery policy.

Zippto should prioritise targeted experiments, city-level
operational improvements and sustainable unit economics.