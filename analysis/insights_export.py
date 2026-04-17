import pandas as pd
import os

def create_master_analysis():
    """Merges clustering and opportunity scores into single truth source."""
    
    clusters = pd.read_csv('outputs/pincode_segments.csv')
    scores = pd.read_csv('outputs/opportunity_scores.csv')
    
    # Since opportunity_scores has everything we need + ranks + scores, and clusters has cluster_label
    # We will merge them together
    
    cols_to_keep = [
        'pincode', 'area_name', 'zone', 'income_tier', 'cluster_label', 
        'opportunity_score', 'rank', 'recommendation', 'avg_daily_orders', 
        'dark_store_count', 'competitor_count', 'yoy_order_growth_pct', 
        'unmet_demand_score', 'competitor_weakness_score', 'market_saturation_score',
        'pincode_lat', 'pincode_lng', 'population_est'
    ]
    
    # Just grab cluster label from clusters
    df = pd.merge(
        scores,
        clusters[['pincode', 'cluster_label']],
        on='pincode',
        how='left'
    )
    
    # Reorder columns
    df = df[[c for c in cols_to_keep if c in df.columns]]
    
    df.to_csv('outputs/master_analysis.csv', index=False)
    print(f"Saved master_analysis.csv with {len(df)} rows.")

if __name__ == "__main__":
    create_master_analysis()
