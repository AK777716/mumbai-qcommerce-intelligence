# Power BI Dashboard Implementation Guide

This guide walks through creating the static presentation visualizations for the Mumbai Q-Commerce Intelligence project.

## Step 1: Connect to Data Source
**Method A: BigQuery (Preferred if you setup GCP)**
1. Open Power BI Desktop.
2. Click **Get Data** > **More...** > **Google BigQuery**.
3. Sign in to your Google Account.
4. Expand your project -> `qcommerce_mumbai` dataset.
5. Select `pincodes_master`, `orders_synthetic`, and `expansion_opportunity_ranks`.
6. Click **Load**.

**Method B: CSV Fallback**
1. Open Power BI Desktop.
2. Click **Get Data** > **Text/CSV**.
3. Navigate to `outputs/master_analysis.csv` and click Open.
4. Ensure the columns loaded correctly and click **Load**.

## Step 2: Build Visualizations

### Visual 1: Mumbai Opportunity Map
- **Type:** Filled Map or Map (Scatter)
- **Settings:**
  - Location/Latitude: `pincode_lat`
  - Longitude: `pincode_lng`
  - Legend/Tooltips: `area_name`, `pincode`
  - Bubble Size / Values: `opportunity_score`
  - Visual formatting: Change data colors based on the `recommendation` column. Create a conditional formatting rule: If "Expand Now" -> Green (#1D9E75), if "Monitor" -> Amber, if "Hold" -> Red.

### Visual 2: Top Level KPIs
- **Type:** Card (Use the multi-row card or 4 individual cards arranged in a row at the top)
- **Card 1:** Count of `pincode` (Rename to "Total Pincodes")
- **Card 2:** Count of `pincode` filtered to `recommendation` = 'Expand Now'
- **Card 3:** Average of `opportunity_score`
- **Card 4:** Sum of `avg_daily_orders`

### Visual 3: Zone x Hour Demand Matrix Heatmap
- **Type:** Matrix
- **Settings:**
  - Rows: `zone`
  - Columns: `order_hour` (from orders_synthetic table, make sure to establish a relationship if not using master_analysis.csv)
  - Values: Count of `order_id` (or just Total Orders if pre-aggregated)
- **Formatting:** Turn on Background Color under Conditional Formatting for values. Select a color scale (e.g., light blue to dark blue) to create the heatmap effect.

### Visual 4: Competitor Density vs. Delivery Speed Scatter Plot
- **Type:** Scatter chart
- **Settings:**
  - X Axis: `competitor_count`
  - Y Axis: `avg_delivery_time_mins`
  - Details/Values: `area_name`
  - Legend: `zone`
  - Size: `avg_daily_orders`
- **Analysis Idea:** This visual instantly shows which zones have high delivery times despite (or due to lack of) competitor presence, helping pinpoint under-served but high demand areas.

## Step 3: Polish and Cross-Filtering
1. Confirm cross-filtering is enabled (default behavior). Clicking a zone in the scatter plot should filter the map and matrices.
2. Add a Slicer visual for `income_tier` on the left pane.
3. Apply standard corporate branding using your designated theme colors (Primary: #1D9E75).
4. Save the file and export as PDF to include in your portfolio!
