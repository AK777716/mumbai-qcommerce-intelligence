import pandas as pd
import numpy as np
import os

def calculate_opportunity_scores():
    """Calculates weighted opportunity scores for Python contexts."""
    os.makedirs('outputs', exist_ok=True)
    
    pincodes = pd.read_csv('data/pincodes_master.csv')
    signals = pd.read_csv('data/market_signals.csv')
    
    df = pd.merge(pincodes, signals, on='pincode')
    
    # Normalizing values for formula
    df['income_tier_score'] = df['income_tier'].map({'High': 100, 'Mid': 60, 'Low': 30}).fillna(30)
    
    # Normalize YoY Growth
    min_yoy = df['yoy_order_growth_pct'].min()
    max_yoy = df['yoy_order_growth_pct'].max()
    df['yoy_norm'] = (df['yoy_order_growth_pct'] - min_yoy) / (max_yoy - min_yoy) * 100
    
    # Compute Score
    df['opportunity_score'] = (
        0.35 * df['unmet_demand_score'] +
        0.25 * df['yoy_norm'] +
        0.20 * df['competitor_weakness_score'] +
        0.15 * (100 - df['market_saturation_score']) +
        0.05 * df['income_tier_score']
    )
    
    # Cap between 0 and 100
    df['opportunity_score'] = np.clip(df['opportunity_score'], 0, 100).round(2)
    
    # Rank and Recommendation
    df['rank'] = df['opportunity_score'].rank(ascending=False, method='min').astype(int)
    
    def get_rec(score):
        if score > 75: return 'Expand Now'
        if score >= 50: return 'Monitor'
        return 'Hold'
        
    df['recommendation'] = df['opportunity_score'].apply(get_rec)
    
    df = df.sort_values(by='rank')
    
    print("\n--- Top 15 Pincodes for Expansion ---")
    print(df[['rank', 'pincode', 'area_name', 'zone', 'opportunity_score', 'recommendation']].head(15).to_string(index=False))
    
    df.to_csv('outputs/opportunity_scores.csv', index=False)
    print(f"\nSaved raw opportunity scores to outputs/opportunity_scores.csv")

if __name__ == "__main__":
    calculate_opportunity_scores()
