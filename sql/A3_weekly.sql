-- A3: Calculate SLA compliance by project week

SELECT
    CAST(STRFTIME('%W', order_ts) AS INTEGER) - 43 AS week,

    COUNT(*) AS delivered_orders,

    SUM(
        CASE
            WHEN delivery_minutes <= 10 THEN 1
            ELSE 0
        END
    ) AS on_time_orders,

    SUM(
        CASE
            WHEN delivery_minutes > 10 THEN 1
            ELSE 0
        END
    ) AS late_orders,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN delivery_minutes <= 10 THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS sla_compliance_pct

FROM orders_clean
WHERE status = 'delivered'
GROUP BY week
ORDER BY week;
