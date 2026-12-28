# Quick-Commerce SLA Dashboard

## C1. Dashboard Worksheets

Data source: orders_clean.csv
Date range: 2–29 November 2026
Filter: Delivered orders only
SLA target: 90%

| Worksheet | Question Answered | Chart Type | Columns | Rows | Colour | Filter | Expected Values |
|---|---|---|---|---|---|---|---|
| SLA KPI | Are we meeting the target? | KPI Card | None | None | Red if below target, green otherwise | City | 84.26% vs 90% |
| Weekly Trend | Is compliance improving? | Line Chart | Week | Compliance | Blue | City | 86.51%, 85.52%, 83.73%, 81.26% |
| Daypart | Which time has the most delays? | Bar Chart | Daypart | Compliance | Red below 90%, green otherwise | City | Evening: 70.26%, Others: above 92% |
| Cluster | Which clusters need attention? | Bar Chart | Compliance | Cluster | Red below 90%, green otherwise | City, Top N | Whitefield: 74.46% |
| Category | Which categories perform poorly? | Bar Chart | Compliance | Category | Red below 90%, green otherwise | City | Fruits: 80.07%, Ice Cream: 83.07% |

## C2. Filters and Parameters

### City Filter

- Options: All, Mumbai and Bengaluru.
- Default: All.
- Applies to all five worksheets.

### Top N Parameter

- Data type: Integer.
- Default value: 5.
- Minimum: 3.
- Maximum: 8.
- Step size: 1.

Display the top N clusters ranked by excess late
deliveries, from highest to lowest.

Excess late = Actual late orders -
(Delivered orders x Overall network late rate).

### Annotations

Annotations for the All Cities view:

1. Weekly Trend (Point - Week 4):
   Compliance dropped to 81.26%, a decline of 5.25
   percentage points from Week 1.

2. Daypart (Mark - Evening):
   Evening compliance is 70.26%, with 1033.95
   excess late deliveries.

3. Cluster (Mark - Whitefield):
   Whitefield compliance is 74.46%, with 242.85
   excess late deliveries.

Update annotations when the city filter changes.

## C3. Dashboard Layout

Dashboard size: 1200 x 768 pixels.

- Top: Dashboard title, filters and SLA KPI.
- Middle left: Weekly trend.
- Middle right: Daypart compliance.
- Bottom left: Cluster performance.
- Bottom right: Category performance.

This layout shows overall performance first,
followed by detailed analysis.

Refresh frequency: Daily.

Daily refresh is sufficient for monitoring performance
and reduces the cost of real-time data processing.
