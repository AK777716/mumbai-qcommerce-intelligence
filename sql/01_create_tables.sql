-- 01_create_tables.sql
-- Description: Creates the baseline tables for the Mumbai Q-Commerce system.
-- Assumes CSVs have been loaded into BigQuery either via UI or bq load.

-- Replace `YOUR_PROJECT_ID` with your actual project ID in BigQuery.
-- Ensure the dataset `qcommerce_mumbai` is created prior.

CREATE OR REPLACE TABLE `YOUR_PROJECT_ID.qcommerce_mumbai.pincodes_master` (
    pincode INT64 OPTIONS(description="6-digit Mumbai pincode"),
    area_name STRING OPTIONS(description="Common name for the area"),
    zone STRING OPTIONS(description="Geographic zone in Mumbai"),
    population_est INT64 OPTIONS(description="Estimated population in pincode"),
    income_tier STRING OPTIONS(description="Predominant income tier (High, Mid, Low)"),
    avg_daily_orders INT64 OPTIONS(description="Average daily q-commerce orders"),
    dark_store_count INT64 OPTIONS(description="Number of active dark stores in area"),
    competitor_count INT64 OPTIONS(description="Number of competitor apps active"),
    avg_delivery_time_mins FLOAT64 OPTIONS(description="Average delivery time in minutes"),
    pincode_lat FLOAT64 OPTIONS(description="Latitude representing pincode centroid"),
    pincode_lng FLOAT64 OPTIONS(description="Longitude representing pincode centroid")
);

CREATE OR REPLACE TABLE `YOUR_PROJECT_ID.qcommerce_mumbai.orders_synthetic` (
    order_id STRING OPTIONS(description="Unique identifier for order"),
    pincode INT64 OPTIONS(description="Delivery destination pincode"),
    order_date DATE OPTIONS(description="Date of order placement"),
    order_hour INT64 OPTIONS(description="Hour of day (0-23)"),
    order_day_of_week STRING OPTIONS(description="Day of week"),
    category STRING OPTIONS(description="Primary category of items ordered"),
    order_value FLOAT64 OPTIONS(description="Total cart value"),
    delivery_time_mins FLOAT64 OPTIONS(description="Actual delivery time in minutes"),
    fulfillment_status STRING OPTIONS(description="Final order status"),
    is_repeat_customer BOOLEAN OPTIONS(description="Whether the user had ordered before"),
    discount_applied FLOAT64 OPTIONS(description="Total discount value applied"),
    platform STRING OPTIONS(description="Platform order was placed on")
);

CREATE OR REPLACE TABLE `YOUR_PROJECT_ID.qcommerce_mumbai.market_signals` (
    pincode INT64 OPTIONS(description="6-digit Mumbai pincode"),
    search_demand_index FLOAT64 OPTIONS(description="Normalized search volume index (0-100)"),
    unmet_demand_score FLOAT64 OPTIONS(description="Calculated unmet demand based on searches and population vs stores"),
    competitor_avg_rating FLOAT64 OPTIONS(description="Average app rating of competitors in area"),
    competitor_weakness_score FLOAT64 OPTIONS(description="Inverse of competitor strength (0-100)"),
    yoy_order_growth_pct FLOAT64 OPTIONS(description="Year over year growth in order volume (%)"),
    market_saturation_score FLOAT64 OPTIONS(description="Density of stores vs order volume (0-100)"),
    last_updated DATE OPTIONS(description="Date data was last refreshed")
);
