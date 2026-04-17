import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# App Config
st.set_page_config(
    page_title="Mumbai Q-Commerce Intelligence",
    page_icon="🗺️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Data
@st.cache_data
def load_data():
    try:
        # Ensure paths are robust by calculating relative to app.py location
        base_dir = os.path.dirname(os.path.abspath(__file__))
        df = pd.read_csv(os.path.join(base_dir, '..', 'outputs', 'master_analysis.csv'))
        
        # Load orders for heatmap if available
        try:
            orders_df = pd.read_csv(os.path.join(base_dir, '..', 'data', 'orders_synthetic.csv'))
        except FileNotFoundError:
            orders_df = pd.DataFrame()
            
        return df, orders_df
    except FileNotFoundError:
        return None, None

df, orders_df = load_data()

if df is None:
    st.error("Data not found. Please run the data generation and analysis scripts first.")
    st.stop()

# --- SIDEBAR ---
st.sidebar.title("🗺️ Q-Commerce Gen")
st.sidebar.caption("Mumbai Expansion Intelligence")

# Filters
zones = st.sidebar.multiselect("Zone", options=df['zone'].unique(), default=list(df['zone'].unique()))
incomes = st.sidebar.multiselect("Income Tier", options=df['income_tier'].unique(), default=list(df['income_tier'].unique()))
recs = st.sidebar.multiselect("Recommendation", options=df['recommendation'].unique(), default=list(df['recommendation'].unique()))
segments_unique = [str(x) for x in df['cluster_label'].unique() if pd.notna(x)]
segments = st.sidebar.multiselect("Segment", options=segments_unique, default=segments_unique)

if st.sidebar.button("Reset Filters"):
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("*Based on synthetic data modeling 120 Mumbai pincodes*")

# Filter DataFrame
filtered_df = df[
    (df['zone'].isin(zones)) & 
    (df['income_tier'].isin(incomes)) & 
    (df['recommendation'].isin(recs)) & 
    (df['cluster_label'].isin(segments))
]

# --- TABS ---
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Overview Dashboard", 
    "Pincode Explorer", 
    "Scenario Simulator ⭐",
    "Segment Analysis",
    "Business Memo"
])

def color_recommendation(val):
    if val == "Expand Now": return "color: #1D9E75; font-weight: bold;"
    if val == "Monitor": return "color: #FFA500; font-weight: bold;"
    return "color: #FF4B4B; font-weight: bold;"

# --- TAB 1: Overview Dashboard ---
with tab1:
    # KPIs
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Pincodes Analyzed", f"{len(filtered_df)} / {len(df)}")
    expand_count = len(filtered_df[filtered_df['recommendation'] == 'Expand Now'])
    c2.metric("Expand Now Opportunities", expand_count)
    avg_score = filtered_df['opportunity_score'].mean()
    c3.metric("Avg Opportunity Score", f"{avg_score:.1f}" if pd.notna(avg_score) else "N/A")
    total_orders = filtered_df['avg_daily_orders'].sum()
    c4.metric("Total Daily Orders", f"{total_orders:,}")
    
    st.markdown("---")
    
    col1, col2 = st.columns([6, 4])
    
    with col1:
        st.subheader("Geographic Opportunity Coverage")
        if not filtered_df.empty:
            color_map = {'Expand Now': '#1D9E75', 'Monitor': '#FFA500', 'Hold': '#FF4B4B'}
            fig_map = px.scatter_mapbox(
                filtered_df,
                lat="pincode_lat", lon="pincode_lng",
                color="recommendation",
                size="avg_daily_orders",
                hover_name="area_name",
                hover_data={"pincode": True, "zone": True, "opportunity_score": True, "pincode_lat": False, "pincode_lng": False},
                color_discrete_map=color_map,
                zoom=10, height=500
            )
            fig_map.update_layout(mapbox_style="open-street-map")
            st.plotly_chart(fig_map, use_container_width=True)
            
    with col2:
        st.subheader("Top Expansion Targets")
        if not filtered_df.empty:
            top_targets = filtered_df.nlargest(15, 'opportunity_score').sort_values('opportunity_score', ascending=True)
            fig_bar = px.bar(
                top_targets, 
                x='opportunity_score', 
                y='area_name', 
                color='recommendation', 
                orientation='h',
                color_discrete_map=color_map,
                height=500
            )
            fig_bar.update_layout(showlegend=False, yaxis_title="")
            st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown("---")
    st.subheader("Demand Drivers")
    c_bottom1, c_bottom2 = st.columns(2)
    with c_bottom1:
        if not orders_df.empty:
            df_heat = orders_df[orders_df['pincode'].isin(filtered_df['pincode'])]
            if not df_heat.empty:
                cat_vol = df_heat.groupby(['zone', 'category']).size().reset_index(name='orders')
                fig_cat = px.bar(cat_vol, x='zone', y='orders', color='category', title="Order Volume by Zone & Category")
                st.plotly_chart(fig_cat, use_container_width=True)
            else:
                st.info("No orders data for selected filters.")
    with c_bottom2:
        if not orders_df.empty:
            df_heat = orders_df[orders_df['pincode'].isin(filtered_df['pincode'])]
            if not df_heat.empty:
                hourly = df_heat.groupby(['order_hour', 'zone']).size().reset_index(name='orders')
                fig_line = px.line(hourly, x='order_hour', y='orders', color='zone', title="Average Hourly Demand Curve")
                fig_line.update_layout(xaxis_title="Hour of Day", yaxis_title="Total Orders")
                st.plotly_chart(fig_line, use_container_width=True)

# --- TAB 2: Pincode Explorer ---
with tab2:
    st.subheader("Pincode Data Directory")
    
    display_df = filtered_df[['rank', 'pincode', 'area_name', 'zone', 'income_tier', 'cluster_label', 
                              'opportunity_score', 'recommendation', 'avg_daily_orders', 'dark_store_count',
                              'competitor_count', 'yoy_order_growth_pct']].sort_values('rank')
                              
    st.dataframe(
        display_df.style.map(color_recommendation, subset=['recommendation']),
        height=300,
        use_container_width=True
    )
    
    csv_data = display_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Data as CSV",
        data=csv_data,
        file_name='pincode_market_data.csv',
        mime='text/csv'
    )
    
    st.markdown("---")
    st.subheader("Growth vs Readiness Matrix")
    if not filtered_df.empty:
        fig_scatter = px.scatter(
            filtered_df,
            x='unmet_demand_score',
            y='yoy_order_growth_pct',
            size='population_est',
            color='zone',
            hover_name='area_name',
            title="Unmet Demand vs Growth (Bubble size = Population)"
        )
        
        # Quadrant lines
        fig_scatter.add_vline(x=50, line_dash="dash", line_color="gray")
        fig_scatter.add_hline(y=15, line_dash="dash", line_color="gray")
        
        # Annotations
        fig_scatter.add_annotation(x=80, y=35, text="Priority Targets", showarrow=False, font=dict(color="green", size=14))
        fig_scatter.add_annotation(x=20, y=35, text="Watch List", showarrow=False, font=dict(color="orange", size=14))
        fig_scatter.add_annotation(x=80, y=0, text="Steady Earners", showarrow=False, font=dict(color="blue", size=14))
        fig_scatter.add_annotation(x=20, y=0, text="Low Priority", showarrow=False, font=dict(color="red", size=14))
        
        fig_scatter.update_layout(height=500)
        st.plotly_chart(fig_scatter, use_container_width=True)

# --- TAB 3: Scenario Simulator ---
with tab3:
    st.header("Customize Your Expansion Strategy")
    st.markdown("Adjust the weight of each factor to see how expansion priorities change in real-time.")
    
    sc1, sc2 = st.columns([1, 2])
    
    with sc1:
        st.subheader("Strategic Weights")
        w_unmet = st.slider("Unmet Demand", 0, 100, 35)
        w_yoy = st.slider("YoY Growth", 0, 100, 25)
        w_comp = st.slider("Competitor Weakness", 0, 100, 20)
        w_sat = st.slider("Market Saturation (Penalty)", 0, 100, 15)
        w_inc = st.slider("Income Tier", 0, 100, 5)
        
        total_w = w_unmet + w_yoy + w_comp + w_sat + w_inc
        
        color = "green" if total_w == 100 else ("orange" if 90 <= total_w <= 110 else "red")
        st.markdown(f"**Total Weight:** <span style='color:{color}; font-size:1.2em'>{total_w}</span>", unsafe_allow_html=True)
        
        show_diff = st.toggle("Compare with Default Weights", value=True)
        
    with sc2:
        # Recompute scores
        sim_df = filtered_df.copy()
        
        # Ensure yoy_norm exists locally for approx calc
        min_yoy = sim_df['yoy_order_growth_pct'].min()
        max_yoy = sim_df['yoy_order_growth_pct'].max()
        if max_yoy > min_yoy:
            sim_df['yoy_norm'] = (sim_df['yoy_order_growth_pct'] - min_yoy) / (max_yoy - min_yoy) * 100
        else:
            sim_df['yoy_norm'] = 0
            
        sim_df['income_tier_score'] = sim_df['income_tier'].map({'High': 100, 'Mid': 60, 'Low': 30}).fillna(30)
        
        # Calculate new score based on sum
        norm_factor = total_w if total_w > 0 else 1 
        
        sim_df['new_score'] = (
            (w_unmet/norm_factor) * sim_df['unmet_demand_score'] + 
            (w_yoy/norm_factor) * sim_df['yoy_norm'] + 
            (w_comp/norm_factor) * sim_df['competitor_weakness_score'] + 
            (w_sat/norm_factor) * (100 - sim_df['market_saturation_score']) + 
            (w_inc/norm_factor) * sim_df['income_tier_score']
        )
        
        sim_df['new_rank'] = sim_df['new_score'].rank(ascending=False, method='min').astype(int)
        
        top10_sim = sim_df.nsmallest(10, 'new_rank')
        
        if show_diff:
            # Check the top 1 movement
            top_new_area = top10_sim['area_name'].iloc[0] if not top10_sim.empty else ""
            if top_new_area:
                old_rank_of_new_top = df.loc[df['area_name'] == top_new_area, 'rank'].values
                old_r = old_rank_of_new_top[0] if len(old_rank_of_new_top) > 0 else "N/A"
                
                st.info(f"💡 **Dynamic Insight:** Under this strategy, {top_new_area} moves from Rank {old_r} → Rank 1")
            
            top10_sim['Rank Change'] = top10_sim.apply(
                lambda r: f"↑ {r['rank'] - r['new_rank']}" if r['new_rank'] < r['rank'] else (f"↓ {r['new_rank'] - r['rank']}" if r['new_rank'] > r['rank'] else "-"), 
                axis=1
            )
            display_cols = ['new_rank', 'Rank Change', 'area_name', 'zone', 'new_score', 'opportunity_score']
        else:
            display_cols = ['new_rank', 'area_name', 'zone', 'new_score']

        top10_sim['new_score'] = top10_sim['new_score'].round(2)
        st.dataframe(top10_sim[display_cols].rename(columns={'new_score': 'Simulated Score'}), use_container_width=True)
            
        if not top10_sim.empty:
            fig_sim_bar = px.bar(
                top10_sim.sort_values('new_score', ascending=True),
                x='new_score', y='area_name', orientation='h',
                title="Top 10 Simulated Expansion Targets"
            )
            st.plotly_chart(fig_sim_bar, use_container_width=True)

# --- TAB 4: Segment Analysis ---
with tab4:
    st.subheader("Market Segment Profiles")
    
    s1, s2, s3, s4 = st.columns(4)
    segs = filtered_df.groupby('cluster_label')
    
    # Render Cards
    col_idx = 0
    cols = [s1, s2, s3, s4]
    for seg_name, seg_data in segs:
        with cols[col_idx % 4]:
            st.markdown(f"### {seg_name}")
            st.metric("Pincodes", len(seg_data))
            st.metric("Avg Score", f"{seg_data['opportunity_score'].mean():.1f}")
            top_3 = ", ".join(seg_data.nlargest(3, 'opportunity_score')['area_name'].tolist())
            st.caption(f"Top Areas: {top_3}")
            st.markdown("---")
        col_idx += 1
            
    col_rad, col_map = st.columns(2)
    with col_rad:
        if not filtered_df.empty:
            radar_df = filtered_df.groupby('cluster_label')[['avg_daily_orders', 'unmet_demand_score', 'yoy_order_growth_pct', 'competitor_weakness_score']].mean().reset_index()
            # Normalize for radar
            for c in radar_df.columns[1:]:
                max_val = radar_df[c].max()
                if max_val > 0:
                    radar_df[c] = radar_df[c] / max_val
                
            fig_rad = go.Figure()
            for i, row in radar_df.iterrows():
                fig_rad.add_trace(go.Scatterpolar(
                    r=row[1:].tolist() + [row[1]],
                    theta=radar_df.columns[1:].tolist() + [radar_df.columns[1]],
                    fill='toself',
                    name=row['cluster_label']
                ))
            fig_rad.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 1])), title="Segment Characteristics")
            st.plotly_chart(fig_rad, use_container_width=True)
            
    with col_map:
        if not filtered_df.empty:
            fig_clust_map = px.scatter_mapbox(
                filtered_df,
                lat="pincode_lat", lon="pincode_lng",
                color="cluster_label",
                size="avg_daily_orders",
                hover_name="area_name",
                zoom=10, height=400,
                title="Segments Map View"
            )
            fig_clust_map.update_layout(mapbox_style="carto-positron")
            st.plotly_chart(fig_clust_map, use_container_width=True)

# --- TAB 5: Business Memo ---
with tab5:
    try:
        memo_path = os.path.join(os.path.dirname(__file__), '..', 'outputs', 'expansion_memo.md')
        with open(memo_path, 'r', encoding='utf-8') as f:
            memo_content = f.read()
        st.markdown(memo_content)
        
        st.download_button(
            label="Download Memo",
            data=memo_content,
            file_name="expansion_memo.md",
            mime="text/markdown"
        )
    except FileNotFoundError:
        st.warning("Memo file not found. It will be drafted after analysis is completed.")
