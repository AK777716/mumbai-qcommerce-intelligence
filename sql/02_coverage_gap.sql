-- 02_coverage_gap.sql
-- Calculate coverage gap per pincode
-- A high score means: high demand, low supply = expansion opportunity

CREATE OR REPLACE TABLE `YOUR_PROJECT_ID.qcommerce_mumbai.coverage_gap` AS
WITH raw_gap AS (
  SELECT 
    p.pincode,
    p.area_name,
    p.zone,
    m.unmet_demand_score,
    p.dark_store_count,
    -- Subtracting penalty for having dark stores already
    (m.unmet_demand_score - (p.dark_store_count * 20)) AS raw_score
  FROM `YOUR_PROJECT_ID.qcommerce_mumbai.pincodes_master` p
  JOIN `YOUR_PROJECT_ID.qcommerce_mumbai.market_signals` m 
    ON p.pincode = m.pincode
),
normalized_gap AS (
  SELECT
    pincode,
    area_name,
    zone,
    unmet_demand_score,
    dark_store_count,
    raw_score,
    (raw_score - MIN(raw_score) OVER()) / (MAX(raw_score) OVER() - MIN(raw_score) OVER()) * 100 AS coverage_gap_score
  FROM raw_gap
)

SELECT
  pincode,
  area_name,
  zone,
  ROUND(coverage_gap_score, 2) AS coverage_gap_score,
  CASE 
    WHEN coverage_gap_score >= 70 THEN 'High'
    WHEN coverage_gap_score >= 40 THEN 'Med'
    ELSE 'Low'
  END AS demand_tier
FROM normalized_gap
ORDER BY coverage_gap_score DESC;
