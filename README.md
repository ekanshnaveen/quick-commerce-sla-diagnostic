# Quick-Commerce Delivery SLA Diagnostic

## Project Overview
This project analyses quick-commerce delivery performance across Mumbai and Bengaluru using Python, Pandas and SQL.

## A1. Data Cleaning
- Raw records: 20,702
- Duplicates removed: 240
- Test records removed: 30
- Clean records: 20,432
- Cancelled orders: 660
- Delivered orders: 19,772

## A2. Overall SLA Analysis
- SLA promise: 10 minutes (inclusive)
- On-time orders: 16,659
- Late orders: 3,113
- Overall SLA compliance: 84.26%
- Target: 90%
- Shortfall: 5.74 percentage points

## A3. City and Weekly Analysis
| Segment | Delivered | On-time | SLA % |
|---|---:|---:|---:|
| Mumbai | 9,947 | 8,316 | 83.60 |
| Bengaluru | 9,825 | 8,343 | 84.92 |
| Week 1 | 4,936 | 4,270 | 86.51 |
| Week 2 | 4,960 | 4,242 | 85.52 |
| Week 3 | 4,935 | 4,132 | 83.73 |
| Week 4 | 4,941 | 4,015 | 81.26 |

## A4. Stakeholder Analysis
The Regional Operations Director needs to review delivery SLA performance and prioritize bottlenecks weekly so that city operations teams can take targeted corrective actions and improve compliance towards the 90% target.

## B1. Daypart Analysis
Evening had the lowest SLA compliance at 70.26%. Other dayparts were above 92%.

## B2. Cluster Analysis
Bengaluru Whitefield was the weakest cluster, with 74.46% SLA compliance.

## B3. Category Analysis
Fruits & Vegetables had the lowest category compliance at 80.07%, followed by Ice Cream & Frozen at 83.07%.

## B4. Excess Late Orders
| Segment | Excess late orders |
|---|---:|
| Evening | 1,033.95 |
| Bengaluru Whitefield | 242.85 |
| Mumbai Fruits & Vegetables | 195.15 |

These segments overlap, so their excess late orders should not be added together.

## B5. Statistical Validation
The 95% confidence intervals for Evening, Whitefield and Mumbai Fruits & Vegetables excluded zero. Ice Cream & Frozen versus Grocery outside Evening included zero, so an independent category effect was not established.

## C. Dashboard Specification
See `dashboard_spec.md` for the dashboard worksheets, filters, annotations and layout.

## D. AI and Pipeline Validation
The pipeline reproduced the cleaning and SLA results. Raw records: 20,702. Clean records: 20,432. Delivered orders: 19,772. Overall SLA: 84.26%.

## E1. Recommendation
Prioritize Evening delivery performance, Bengaluru Whitefield and Mumbai Fruits & Vegetables. Investigate operational causes before deciding on corrective actions.

## E2. Manager Explanation
Approximately 84 out of every 100 delivered orders met the 10-minute promise, below the 90% target. The average delivery time alone does not describe SLA compliance.

## E3. Weekly Evening Analysis
Evening order share increased from 35.09% in Week 1 to 40.60% in Week 4. Evening SLA declined from 75.81% to 64.91%, while other-hours SLA remained above 92%.

## E4. AI Usage and Validation
ChatGPT was used to assist with Python, SQL, analysis and documentation. Outputs were checked against executed code, data counts and SQL/Pandas comparisons. Unsupported causal explanations were removed or labelled as hypotheses. The actual AI plan/tier used should be disclosed accurately.

## E5. Limitations and Next Steps
The dataset does not contain rider, staffing, weather or store-processing information. Therefore, the analysis identifies where delivery delays occur but cannot establish their causes. Next steps are to investigate the Evening period, Whitefield and Mumbai Fruits & Vegetables using additional operational data.

## Project Files
- `make_data.py`: Original data generator
- `clean.py`: Data cleaning
- `pipeline.py`: Reproducible cleaning and summary pipeline
- `analysis.py`: Analysis and validation
- `dashboard_spec.md`: Dashboard design
- `sql/`: SQL analysis queries
