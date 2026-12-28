-- B2: Rank clusters by late delivery rate within each city

WITH cluster_metrics AS (
    SELECT
        city,
        cluster,
        COUNT(*) AS delivered_orders,
        SUM(CASE WHEN delivery_minutes > 10
            THEN 1 ELSE 0 END) AS late_orders,
        AVG(CASE WHEN delivery_minutes > 10
            THEN 1.0 ELSE 0.0 END) AS late_rate
    FROM orders_clean
    WHERE status = 'delivered'
    GROUP BY city, cluster
)

SELECT
    city,
    cluster,
    delivered_orders,
    late_orders,
    ROUND(100 * late_rate, 2) AS late_rate_pct,
    ROUND(100 * (1 - late_rate), 2) AS sla_compliance_pct,
    DENSE_RANK() OVER (
        PARTITION BY city
        ORDER BY late_rate DESC
    ) AS cluster_rank
FROM cluster_metrics
ORDER BY city, cluster_rank, cluster;
