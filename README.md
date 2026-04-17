# Mumbai Q-Commerce Hyperlocal Market Intelligence System

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](#)

A comprehensive, end-to-end data engineering and analytics solution for Q-commerce market expansion in Mumbai. This project models 120 Mumbai pincodes and 50,000+ synthetic orders to identify the most lucrative regions for new dark store deployment. It features a complete BigQuery data pipeline, a K-Means clustering segmentation model, and an interactive Streamlit dashboard equipped with a real-time scenario simulator.

## Tech Stack
| Component | Technology | 
| --------- | ---------- |
| Data Synthesis | Python (Pandas, Numpy, Faker) |
| Data Warehouse | Google Cloud BigQuery |
| SQL Analysis | BigQuery SQL |
| Machine Learning | Scikit-Learn (K-Means Clustering) |
| Dashboard UI | Streamlit & Plotly Express |
| Visualization | Power BI |

## Key Insights
- **Western Suburbs Dominate Growth:** Areas like Malad West command an estimated 34% YoY growth pattern with substantial unmet demand metrics, positioning them as prime expansion targets.
- **Navi Mumbai is the New Frontier:** Consistently showing high YoY order growth (>40% in pockets like Belapur), this corridor represents high-ROI potential due to low initial competitor saturation.
- **Bandra & Andheri Reaching Saturation:** Operational focus in these ultra-dense areas must shift from coverage expansion to basket-size optimization and unit economics defense against high competitor counts.

## Resume Highlights
- Built a pincode-level market intelligence system analyzing 50K+ orders across 120 Mumbai pincodes — segmenting markets into 4 strategic tiers using K-Means clustering and a weighted multi-factor opportunity score model.
- Developed an interactive Streamlit app with a live scenario simulator enabling real-time reranking of 120 expansion zones by adjusting demand, competition, and delivery-speed weights — deployed on Streamlit Cloud as a shareable portfolio artifact.

## Setup Instructions

### Local Project Setup
1. Clone this repository to your local machine.
2. Navigate to the root directory `mumbai-qcommerce-intelligence/`.
3. Create a virtual environment and activate it.
   ```bash
   python -m venv venv
   # Windows: venv\Scripts\activate
   # Mac/Linux: source venv/bin/activate
   ```
4. Install all dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Generate the synthetic data:
   ```bash
   python data/generate_data.py
   ```
6. Run the analytics models to segment and score pincodes:
   ```bash
   python analysis/clustering.py
   python analysis/opportunity_score.py
   python analysis/insights_export.py
   ```
7. Launch the Streamlit Dashboard:
   ```bash
   streamlit run dashboard/app.py
   ```

### BigQuery Setup (Optional Cloud Integration)
If you wish to use the provided SQL scripts:
1. Create a Google Cloud Platform account and enable the BigQuery API.
2. Create a new project and note the Project ID.
3. Create a dataset named `qcommerce_mumbai`.
4. Upload `pincodes_master.csv`, `orders_synthetic.csv`, and `market_signals.csv` into the dataset.
5. Replace `YOUR_PROJECT_ID` in the `sql/` folder files with your actual ID, and run scripts `01` to `05` in order.

## Project Structure
```
mumbai-qcommerce-intelligence/
├── data/
│   ├── generate_data.py         
│   ├── pincodes_master.csv      
│   ├── orders_synthetic.csv     
│   └── market_signals.csv       
├── sql/
│   ├── 01_create_tables.sql     
│   ├── 02_coverage_gap.sql      
│   ├── 03_pincode_tiers.sql     
│   ├── 04_demand_heatmap.sql    
│   └── 05_opportunity_score.sql 
├── analysis/
│   ├── clustering.py            
│   ├── opportunity_score.py     
│   └── insights_export.py       
├── dashboard/
│   └── app.py                   
├── outputs/
│   ├── powerbi_guide.md
│   └── expansion_memo.md        
├── requirements.txt
└── .streamlit/config.toml
```

## Screenshots
*(Add your app and Power BI screenshots here after deployment)*
- `App_Overview.png`
- `Simulator_View.png`
- `PowerBI_Dashboard.pdf`

---
**Author:** Akansh
