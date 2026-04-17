import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import os

def run_clustering():
    """Applies K-Means clustering to segment Mumbai pincodes."""
    os.makedirs('outputs', exist_ok=True)
    
    # Check if files exist
    if not os.path.exists('data/pincodes_master.csv') or not os.path.exists('data/market_signals.csv'):
        print("Data files not found. Please run generate_data.py first.")
        return
        
    pincodes = pd.read_csv('data/pincodes_master.csv')
    signals = pd.read_csv('data/market_signals.csv')
    
    df = pd.merge(pincodes, signals, on='pincode')
    
    # Prepare features
    # Encode income tier
    income_map = {'High': 3, 'Mid': 2, 'Low': 1}
    df['income_tier_score'] = df['income_tier'].map(income_map).fillna(1)
    
    features = [
        'avg_daily_orders', 'unmet_demand_score', 'competitor_weakness_score',
        'yoy_order_growth_pct', 'market_saturation_score', 'income_tier_score'
    ]
    
    X = df[features].copy()
    
    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Run KMeans
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    df['cluster_id'] = kmeans.fit_predict(X_scaled)
    
    # Label Clusters based on centroids
    centroids = kmeans.cluster_centers_
    # Decode scaled back to original conceptually for labeling
    # We will map them based on logical assumptions to business labels
    labels_map = {}
    
    # Create a temporary dataframe of centroids
    cent_df = pd.DataFrame(scaler.inverse_transform(centroids), columns=features)
    
    # Logic for labeling
    # Highest avg_daily_orders + relatively lower saturation -> Stars
    # High growth + low saturation -> Growth Bets
    # High saturation + low unmet demand -> Saturated
    # Low on all dims -> Cold Zones
    
    # Sort centroids index to map
    for i, row in cent_df.iterrows():
        if row['avg_daily_orders'] >= cent_df['avg_daily_orders'].quantile(0.5) and row['market_saturation_score'] < cent_df['market_saturation_score'].max():
            labels_map[i] = "Stars"
        elif row['yoy_order_growth_pct'] >= cent_df['yoy_order_growth_pct'].quantile(0.5):
            labels_map[i] = "Growth Bets"
        elif row['market_saturation_score'] >= cent_df['market_saturation_score'].quantile(0.5) and row['unmet_demand_score'] <= cent_df['unmet_demand_score'].median():
            labels_map[i] = "Saturated"
        else:
            labels_map[i] = "Cold Zones"
            
    # Ensure all 4 labels exist, fallback logic
    all_labels = ["Stars", "Growth Bets", "Saturated", "Cold Zones"]
    assigned = list(labels_map.values())
    missing = list(set(all_labels) - set(assigned))
    if missing:
        # Fallback simple mapping based on growth
        sorted_idx = cent_df.sort_values(by='yoy_order_growth_pct').index
        labels_map = {
            sorted_idx[3]: "Growth Bets",
            sorted_idx[2]: "Stars",
            sorted_idx[1]: "Saturated",
            sorted_idx[0]: "Cold Zones"
        }

    df['cluster_label'] = df['cluster_id'].map(labels_map)
    
    # Print Summary Table
    summary = df.groupby('cluster_label')[features].mean().round(2)
    print("\n--- Cluster Summary Table ---")
    print(summary)
    
    df.to_csv('outputs/pincode_segments.csv', index=False)
    print(f"\nSaved clustered output to outputs/pincode_segments.csv")

if __name__ == "__main__":
    run_clustering()
