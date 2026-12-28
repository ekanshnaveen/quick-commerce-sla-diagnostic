# Quick-Commerce Delivery SLA Diagnostic

## Project Overview

This project analyses quick-commerce delivery performance across Mumbai and Bengaluru using Python, Pandas and SQL.

The objective is to identify where delivery delays are concentrated, measure performance against the 10-minute delivery promise and recommend operational priorities to help achieve the 90% SLA target.

**Analysis period:** 2 November – 29 November 2026  
**Cities:** Mumbai and Bengaluru  
**SLA definition:** Delivered orders completed within or exactly 10 minutes.

---

# A. Data Understanding and Preparation

## A1. Data Cleaning

The raw dataset was cleaned before analysis.

### Cleaning steps

1. Loaded the raw orders and dark-store master files.
2. Removed exact duplicate records.
3. Removed test customer records (`customer_id = test_01`).
4. Removed the inconsistent raw city column.
5. Merged the dark-store master using `store_id` to obtain standardized city and cluster information.
6. Checked order ID uniqueness, city and cluster completeness, and delivery-time availability for delivered orders.

### Data reconciliation

| Metric | Count |
|---|---:|
| Raw records | 20,702 |
| Duplicates removed | 240 |
| Test records removed | 30 |
| Clean records | 20,432 |
| Cancelled orders | 660 |
| Delivered orders | 19,772 |

**Why these steps matter:** Skipping duplicate removal would inflate order counts. Keeping test records or inconsistent city values could distort city-level results. An incorrect store mapping could misclassify clusters.

Cancelled orders were retained in the cleaned dataset but excluded from SLA calculations because they do not have a completed delivery time.

## A2. Overall SLA Analysis

### KPI: 10-minute Delivery SLA Compliance

| KPI field | Definition |
|---|---|
| Name | 10-minute Delivery SLA Compliance |
| Definition | Percentage of delivered orders completed within 10 minutes |
| Question answered | What percentage of delivered orders met the delivery promise? |
| Formula | On-time delivered orders ÷ Total delivered orders × 100 |
| Counted on | Delivered orders only |
| Cut by | City, week, daypart, cluster and category |
| Target | 90% |
| Actual starting point | 84.26% |
| Owner | Regional Operations Director |
| Source | Cleaned orders dataset |

### Results

| Metric | Value |
|---|---:|
| Total delivered orders | 19,772 |
| On-time orders (≤ 10 minutes) | 16,659 |
| Late orders (> 10 minutes) | 3,113 |
| SLA compliance | 84.26% |
| Target | 90% |
| Shortfall | 5.74 percentage points |

The 10-minute threshold is inclusive. An order delivered in exactly 10 minutes is considered on time.

There were 173 orders delivered in exactly 10 minutes. Using a strict less-than-10-minute condition would incorrectly exclude these orders.

**Why this matters:** Using the wrong threshold or including cancelled orders would produce an inaccurate SLA result.

## A3. City and Weekly Analysis

### City performance

| City | Delivered | On-time | SLA % |
|---|---:|---:|---:|
| Mumbai | 9,947 | 8,316 | 83.60 |
| Bengaluru | 9,825 | 8,343 | 84.92 |

Bengaluru performed slightly better than Mumbai, but both cities remained below the 90% target.

### Weekly performance

| Week | Delivered | On-time | SLA % |
|---|---:|---:|---:|
| Week 1 | 4,936 | 4,270 | 86.51 |
| Week 2 | 4,960 | 4,242 | 85.52 |
| Week 3 | 4,935 | 4,132 | 83.73 |
| Week 4 | 4,941 | 4,015 | 81.26 |

SLA compliance declined by 5.25 percentage points from Week 1 to Week 4.

**Finding:** Delivery performance deteriorated over the analysis period, despite similar weekly delivered-order volumes.

SQL queries were used for overall, city and weekly SLA calculations. SQL results were compared with Pandas calculations.

## A4. Stakeholder Analysis

### Stakeholder interest and influence

| Stakeholder | Influence | Interest | Engagement |
|---|---|---|---|
| Regional Operations Director | High | High | Manage closely |
| City Operations Heads | High | High | Manage closely |
| Finance Team | High | Low | Keep satisfied |
| Dark-store Managers | Low | High | Keep informed |
| Data Team | Low | High | Keep informed |

### Business question

Why is 10-minute delivery compliance falling in Mumbai and Bengaluru?

### Stakeholder need

The Regional Operations Director needs to review delivery SLA performance and prioritize bottlenecks weekly so that city operations teams can take targeted corrective actions and improve compliance towards the 90% target.

### Expected output

- Regional SLA dashboard.
- City, weekly and operational-segment analysis.
- Prioritized list of performance bottlenecks.
- Action-oriented management recommendations.

---

# B. Diagnostic Analysis

## B1. Daypart Analysis

| Daypart | Delivered orders | Late orders | SLA % |
|---|---:|---:|---:|
| Evening | 7,387 | 2,197 | 70.26 |
| Morning | 3,509 | 274 | 92.19 |
| Midday | 3,253 | 240 | 92.62 |
| Afternoon | 3,739 | 268 | 92.83 |
| Night | 1,884 | 134 | 92.89 |

**Finding:** Evening is the weakest daypart, with only 70.26% SLA compliance. All other dayparts achieved compliance above 92%.

Evening is the highest-priority segment for further operational investigation.

## B2. Cluster Analysis

### Bengaluru

| Cluster | Delivered | Late | SLA % |
|---|---:|---:|---:|
| Whitefield | 2,478 | 633 | 74.46 |
| Koramangala | 2,473 | 289 | 88.31 |
| Indiranagar | 2,399 | 276 | 88.50 |
| HSR Layout | 2,475 | 284 | 88.53 |

### Mumbai

| Cluster | Delivered | Late | SLA % |
|---|---:|---:|---:|
| Lower Parel | 2,534 | 420 | 83.43 |
| Andheri West | 2,466 | 404 | 83.62 |
| Powai | 2,460 | 402 | 83.66 |
| Bandra | 2,487 | 405 | 83.72 |

**Finding:** Bengaluru Whitefield is the weakest cluster, with 74.46% compliance. Mumbai cluster performance is relatively similar, with only a small difference between its best and weakest clusters.

Whitefield should be prioritized for further investigation.

## B3. Category Analysis

### Overall category performance

| Category | Delivered | Late | SLA % |
|---|---:|---:|---:|
| Fruits & Vegetables | 3,874 | 772 | 80.07 |
| Ice Cream & Frozen | 2,387 | 404 | 83.07 |
| Personal Care & Household | 1,877 | 285 | 84.82 |
| Grocery & Staples | 5,429 | 784 | 85.56 |
| Dairy & Bakery | 2,912 | 409 | 85.95 |
| Snacks & Beverages | 3,293 | 459 | 86.06 |

Fruits & Vegetables had the lowest overall category compliance.

### Evening versus other hours

The weakest category segments were also examined by city and daypart.

| Category | City | Period | Delivered | Late | SLA % |
|---|---|---|---:|---:|---:|
| Fruits & Vegetables | Bengaluru | Evening | 592 | 178 | 69.93 |
| Fruits & Vegetables | Bengaluru | Other hours | 1,314 | 89 | 93.23 |
| Fruits & Vegetables | Mumbai | Evening | 637 | 297 | 53.38 |
| Fruits & Vegetables | Mumbai | Other hours | 1,331 | 208 | 84.37 |
| Ice Cream & Frozen | Bengaluru | Evening | 585 | 169 | 71.11 |
| Ice Cream & Frozen | Bengaluru | Other hours | 591 | 44 | 92.55 |
| Ice Cream & Frozen | Mumbai | Evening | 601 | 159 | 73.54 |
| Ice Cream & Frozen | Mumbai | Other hours | 610 | 32 | 94.75 |

**Finding:** Evening performance is weak across both categories and both cities. Mumbai Fruits & Vegetables Evening is particularly concerning, with 53.38% compliance.

## B4. Excess Late Orders

Excess late orders estimate how many additional late orders a segment has compared with the overall late-order rate.

| Segment | Delivered | Late | SLA % | Excess late orders |
|---|---:|---:|---:|---:|
| Evening | 7,387 | 2,197 | 70.26 | 1,033.95 |
| Bengaluru Whitefield | 2,478 | 633 | 74.46 | 242.85 |
| Mumbai Fruits & Vegetables | 1,968 | 505 | 74.34 | 195.15 |

**Formula:**

Expected late orders = Segment delivered orders × Overall late-order rate

Excess late orders = Actual late orders − Expected late orders

**Finding:** Evening has the largest excess late-order contribution, followed by Bengaluru Whitefield and Mumbai Fruits & Vegetables.

These segments overlap. For example, an order can belong to both Evening and Bengaluru Whitefield. Therefore, their excess late orders must not be added together.

## B5. Statistical Validation

A 95% confidence interval was calculated for the difference in mean delivery time between selected segments.

| Comparison | Mean gap (minutes) | 95% CI | Includes zero? |
|---|---:|---|---|
| Evening vs other dayparts | 2.077 | 2.001 to 2.153 | No |
| Whitefield vs other clusters | 1.342 | 1.233 to 1.450 | No |
| Mumbai Fruits vs other Mumbai categories | 1.326 | 1.201 to 1.451 | No |
| Ice Cream vs Grocery, all hours | 0.230 | 0.098 to 0.361 | No |
| Ice Cream vs Grocery, outside Evening | -0.110 | -0.245 to 0.024 | Yes |

**Interpretation:**

- Evening has a statistically higher mean delivery time than other dayparts.
- Whitefield has a statistically higher mean delivery time than other clusters.
- Mumbai Fruits & Vegetables has a statistically higher mean delivery time than other Mumbai categories.
- The Ice Cream versus Grocery difference outside Evening includes zero. An independent category effect was therefore not established.

These calculations use a normal-approximation confidence interval and assume independent observations. Statistical differences do not establish operational causation.

---

# C. Dashboard Specification

The dashboard specification is provided separately in `dashboard_spec.md`.

## C1. Dashboard worksheets

Five worksheets were proposed:

1. SLA KPI overview.
2. Weekly SLA trend.
3. Daypart performance.
4. Cluster performance.
5. Category performance.

Each worksheet is designed to answer a specific operational question and help management identify the weakest segments.

## C2. Filters and annotations

Proposed filters:

- City: All, Mumbai or Bengaluru.
- Top N: configurable from 3 to 8, default 5.
- Ranking based on excess late orders.

Key annotations:

- Week 4 compliance declined to 81.26%, down 5.25 percentage points from Week 1.
- Evening compliance was 70.26%, with approximately 1,033.95 excess late orders.
- Bengaluru Whitefield compliance was 74.46%, with approximately 242.85 excess late orders.

## C3. Layout and refresh

The proposed dashboard layout is 1200 × 768 pixels.

A daily refresh is recommended so that operations teams can monitor changes and identify emerging delivery issues.

---

# D. Data, AI and Pipeline Validation

## D1. AI-assisted data understanding

ChatGPT was used to assist with understanding the project requirements and preparing a structured data-analysis prompt.

The prompt covered:

- Dataset structure and column meanings.
- Data types and quality checks.
- Date range and expected record counts.
- The inclusive 10-minute SLA definition.
- Constraints against inventing unavailable fields or causes.
- Expected output in a structured format.

AI-generated suggestions were checked against the project brief and actual dataset.

## D2. Error audit

The following claims were checked against the available data.

| Claim | Actual evidence | Conclusion |
|---|---|---|
| File contains 20,702 valid orders | 20,702 raw rows; 20,432 clean rows | Raw and clean counts must be distinguished |
| Mumbai has 3,380 delivered orders | Mumbai has 9,947 delivered orders | Incorrect |
| Customer satisfaction is 4.2/5 | No rating column exists | Cannot calculate |
| Average delivery time of 7.68 means almost every order meets SLA | SLA compliance is only 84.26% | Mean does not describe the share within 10 minutes |
| Fastest delivery was 1 minute | Minimum observed delivery time was 2.6 minutes | Incorrect |
| Compliance fell by 12 percentage points | Week 1 to Week 4 decline was 5.25 percentage points | Incorrect |
| Rider shortage caused delays | No rider data is available | Unsupported causal claim |
| Delays increased everywhere | Performance varies by segment | Overgeneralization |

The cleaned dataset contained 20,432 rows and covered 2–29 November 2026. Average delivery time was approximately 7.68 minutes and the minimum was 2.6 minutes.

## D3. Reproducible pipeline

The `pipeline.py` script reproduces the cleaning process and summary calculations.

### Actual execution output

```text
Raw rows: 20702
Duplicates removed: 240
Test records removed: 30
Clean rows: 20432
Cancelled: 660
Delivered: 19772

Overall SLA: 84.26

City SLA:
Bengaluru 84.92
Mumbai 83.60

Worst cluster:
Bengaluru Whitefield 74.46
```

The pipeline was executed and its output was checked against the earlier cleaning and analysis results.

---

# E. Recommendations and Conclusions

## E1. Management recommendation

### Decision

Prioritize operational investigation and improvement in three areas:

| Priority | Segment | SLA compliance | Excess late orders |
|---|---|---:|---:|
| 1 | Evening | 70.26% | 1,033.95 |
| 2 | Bengaluru Whitefield | 74.46% | 242.85 |
| 3 | Mumbai Fruits & Vegetables | 74.34% | 195.15 |

### Recommended actions

1. **Evening operations:** Review delivery performance by store and time period. Investigate order volume, picking and dispatch processes, and delivery capacity.
2. **Bengaluru Whitefield:** Conduct a focused cluster-level review to identify the operational factors associated with its low compliance.
3. **Mumbai Fruits & Vegetables:** Investigate the evening category-level performance and compare store-level processes with better-performing segments.

### Management priority

Track the 10-minute SLA weekly and measure improvement against the 90% target.

The analysis identifies where to investigate. It does not prove why delays occur.

## E2. Manager explanation

Approximately 84 out of every 100 delivered orders met the 10-minute delivery promise. This is below the required 90% target.

The average delivery time was approximately 7.68 minutes, but that does not mean every order was delivered within 10 minutes. In fact, 3,113 delivered orders were late.

Evening operations are the largest concern, with only 70.26% compliance. Bengaluru Whitefield and Mumbai Fruits & Vegetables also require focused investigation.

The next step is to understand the operational causes using additional data before implementing corrective actions.

## E3. Weekly Evening Analysis

| Week | Total orders | Evening orders | Evening share % | Evening SLA % | Other-hours SLA % | Overall SLA % |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 4,936 | 1,732 | 35.09 | 75.81 | 92.29 | 86.51 |
| 2 | 4,960 | 1,786 | 36.01 | 72.17 | 93.04 | 85.52 |
| 3 | 4,935 | 1,863 | 37.75 | 69.03 | 92.64 | 83.73 |
| 4 | 4,941 | 2,006 | 40.60 | 64.91 | 92.44 | 81.26 |

Evening order share increased from 35.09% to 40.60%, while Evening SLA compliance declined from 75.81% to 64.91%.

Other-hours SLA remained above 92% throughout the four weeks.

**Interpretation:** Both the increasing share of Evening orders and the worsening Evening compliance contributed to the overall decline. The available data cannot establish the underlying operational cause.

## E4. AI Usage and Validation

ChatGPT assisted with Python, SQL, data interpretation, documentation and project structuring.

| Project area | AI assistance | Validation |
|---|---|---|
| A1–A4 | Cleaning, KPI and stakeholder documentation | Checked counts, cleaning results and SLA definitions |
| B1–B5 | SQL, segmentation and statistical interpretation | Executed queries and compared results with Pandas |
| C1–C3 | Dashboard specification | Checked proposed metrics against analysis outputs |
| D1–D3 | Prompt design, error audit and pipeline | Executed pipeline and verified output |
| E1–E5 | Recommendations and report writing | Checked recommendations against measured findings and limitations |

**Manual validation performed:**

- Executed the Python scripts.
- Checked raw and clean record counts.
- Compared SQL and Pandas results.
- Verified the inclusive 10-minute SLA calculation.
- Checked statistical confidence intervals.
- Removed unsupported causal claims or labelled them as hypotheses.

**AI plan/tier used:** [Enter the actual ChatGPT plan/tier used during this project. Do not describe a paid tier as free.]

AI-generated outputs were treated as suggestions and not accepted without verification.

## E5. Limitations and Next Steps

### Limitations

The available dataset does not contain:

- Rider availability or capacity.
- Staffing levels.
- Weather conditions.
- Store preparation or processing timestamps.
- Customer satisfaction or rating information.

Therefore, the analysis identifies where delivery delays occur but cannot establish their causes.

### Next steps

1. Obtain store-level and rider-level operational data.
2. Investigate Evening order demand and delivery capacity.
3. Review Bengaluru Whitefield operations.
4. Examine Mumbai Fruits & Vegetables delivery processes.
5. Monitor weekly SLA compliance against the 90% target.
6. Reassess performance after operational changes using comparable metrics.

---

# Project Files

| File | Purpose |
|---|---|
| `make_data.py` | Original data generator |
| `clean.py` | Data cleaning |
| `pipeline.py` | Reproducible cleaning and summary pipeline |
| `analysis.py` | Python analysis and validation |
| `dashboard_spec.md` | Dashboard design specification |
| `sql/A3_overall.sql` | Overall SLA query |
| `sql/A3_city.sql` | City-level SLA query |
| `sql/A3_weekly.sql` | Weekly SLA query |
| `sql/B1_daypart.sql` | Daypart analysis |
| `sql/B2_cluster.sql` | Cluster analysis |

## Final Conclusion

Overall delivery SLA compliance was 84.26%, below the 90% target. Evening operations, Bengaluru Whitefield and Mumbai Fruits & Vegetables emerged as the highest-priority areas for investigation.

The analysis provides a measurable view of delivery performance and a data-backed basis for operational prioritization. Further operational data is required to identify root causes and determine the most effective corrective actions.
