-- 04_demand_heatmap.sql
-- Aggregate orders by: zone × hour_of_day × category

CREATE OR REPLACE TABLE `YOUR_PROJECT_ID.qcommerce_mumbai.demand_heatmap` AS
WITH base_agg AS (
    SELECT 
        p.zone,
        o.order_hour,
        o.category,
        COUNT(o.order_id) AS total_orders,
        AVG(o.order_value) AS avg_order_value
    FROM `YOUR_PROJECT_ID.qcommerce_mumbai.orders_synthetic` o
    JOIN `YOUR_PROJECT_ID.qcommerce_mumbai.pincodes_master` p 
      ON o.pincode = p.pincode
    GROUP BY 1, 2, 3
),
zone_totals AS (
    SELECT
        zone,
        SUM(total_orders) AS zone_daily_volume
    FROM base_agg
    GROUP BY zone
)

SELECT
    b.zone,
    b.order_hour,
    b.category,
    b.total_orders,
    ROUND(b.avg_order_value, 2) AS avg_order_value,
    ROUND((b.total_orders / z.zone_daily_volume) * 100, 2) AS pct_of_daily_volume
FROM base_agg b
JOIN zone_totals z ON b.zone = z.zone
ORDER BY b.zone, b.order_hour, b.category;
