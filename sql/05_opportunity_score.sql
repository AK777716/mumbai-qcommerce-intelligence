-- 05_opportunity_score.sql
-- Final opportunity score using weighted formula

CREATE OR REPLACE TABLE `YOUR_PROJECT_ID.qcommerce_mumbai.expansion_opportunity_ranks` AS
WITH prep AS (
    SELECT 
        p.pincode,
        p.area_name,
        p.zone,
        p.income_tier,
        m.unmet_demand_score,
        m.yoy_order_growth_pct,
        m.competitor_weakness_score,
        m.market_saturation_score,
        CASE p.income_tier
            WHEN 'High' THEN 100
            WHEN 'Mid' THEN 60
            WHEN 'Low' THEN 30
            ELSE 30
        END AS income_tier_score,
        -- Normalize YOY growth as 0-100 (assuming range -5 to 45 approx)
        (m.yoy_order_growth_pct - (-5)) / (45 - (-5)) * 100 AS yoy_norm
    FROM `YOUR_PROJECT_ID.qcommerce_mumbai.pincodes_master` p
    JOIN `YOUR_PROJECT_ID.qcommerce_mumbai.market_signals` m 
      ON p.pincode = m.pincode
),
scored AS (
    SELECT
        pincode,
        area_name,
        zone,
        income_tier,
        (
          0.35 * unmet_demand_score +
          0.25 * yoy_norm +
          0.20 * competitor_weakness_score +
          0.15 * (100 - market_saturation_score) +
          0.05 * income_tier_score
        ) AS raw_opportunity_score
    FROM prep
)

SELECT
    pincode,
    area_name,
    zone,
    income_tier,
    ROUND(raw_opportunity_score, 2) AS opportunity_score,
    CASE 
        WHEN raw_opportunity_score > 75 THEN 'Expand Now'
        WHEN raw_opportunity_score BETWEEN 50 AND 75 THEN 'Monitor'
        ELSE 'Hold'
    END AS recommendation
FROM scored
ORDER BY raw_opportunity_score DESC;
