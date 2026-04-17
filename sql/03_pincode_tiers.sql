-- 03_pincode_tiers.sql
-- Classify each pincode into a strategic tier

CREATE OR REPLACE TABLE `YOUR_PROJECT_ID.qcommerce_mumbai.pincode_tiers` AS
SELECT 
  p.pincode,
  p.area_name,
  p.zone,
  p.avg_daily_orders,
  p.dark_store_count,
  p.competitor_count,
  m.unmet_demand_score,
  m.yoy_order_growth_pct,
  CASE
    WHEN p.avg_daily_orders > 200 AND p.dark_store_count >= 2 THEN 'STAR'
    WHEN m.unmet_demand_score > 60 AND p.dark_store_count <= 2 AND m.yoy_order_growth_pct > 15 THEN 'GROWTH_BET'
    WHEN p.competitor_count >= 3 AND m.unmet_demand_score < 40 THEN 'SATURATED'
    WHEN p.avg_daily_orders < 100 AND m.yoy_order_growth_pct < 10 THEN 'COLD_ZONE'
    WHEN p.avg_daily_orders BETWEEN 100 AND 200 AND m.yoy_order_growth_pct > 10 AND p.competitor_count <= 2 THEN 'EMERGING'
    ELSE 'OTHER'
  END AS tier_label
FROM `YOUR_PROJECT_ID.qcommerce_mumbai.pincodes_master` p
JOIN `YOUR_PROJECT_ID.qcommerce_mumbai.market_signals` m 
  ON p.pincode = m.pincode;
