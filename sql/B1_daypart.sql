-- B1: SLA compliance by daypart

WITH daypart_data AS (
    SELECT *,
        CASE
            WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER)
                BETWEEN 7 AND 10 THEN 'Morning'
            WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER)
                BETWEEN 11 AND 14 THEN 'Midday'
            WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER)
                BETWEEN 15 AND 18 THEN 'Afternoon'
            WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER)
                BETWEEN 19 AND 21 THEN 'Evening'
            WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER)
                BETWEEN 22 AND 23 THEN 'Night'
            ELSE 'Other'
        END AS daypart
    FROM orders_clean
    WHERE status = 'delivered'
)

SELECT
    daypart,
    COUNT(*) AS delivered_orders,
    SUM(CASE WHEN delivery_minutes > 10
        THEN 1 ELSE 0 END) AS late_orders,
    ROUND(100.0 * AVG(
        CASE WHEN delivery_minutes <= 10
        THEN 1.0 ELSE 0.0 END
    ), 2) AS sla_compliance_pct
FROM daypart_data
GROUP BY daypart
ORDER BY sla_compliance_pct;
