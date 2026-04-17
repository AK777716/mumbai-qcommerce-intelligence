import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)
os.makedirs('outputs', exist_ok=True)

def generate_pincodes_master():
    """Generates the master list of 120 Mumbai pincodes with realistic demographics."""
    
    # Pre-defined real Mumbai pincodes by zone
    zones = {
        'West': [
            (400050, 'Bandra West'), (400051, 'Bandra East'), (400052, 'Khar'), 
            (400053, 'Santacruz West'), (400054, 'Santacruz East'), (400055, 'Vile Parle West'), 
            (400056, 'Vile Parle East'), (400057, 'Andheri West'), (400058, 'Andheri East'), 
            (400059, 'Jogeshwari West'), (400060, 'Jogeshwari East'), (400061, 'Goregaon West'), 
            (400062, 'Goregaon East'), (400063, 'Malad West'), (400064, 'Malad East'), 
            (400066, 'Kandivali West'), (400067, 'Kandivali East'), (400068, 'Borivali West'), 
            (400069, 'Borivali East'), (400091, 'Dahisar East'), (400092, 'Dahisar West'), 
            (400101, 'Mira Road'), (400103, 'Bhayander West')
        ],
        'South': [
            (400001, 'Fort'), (400002, 'CST'), (400003, 'Masjid'), (400004, 'Girgaon'), 
            (400005, 'Colaba'), (400006, 'Malabar Hill'), (400007, 'Grant Road'), 
            (400008, 'Mumbai Central'), (400009, 'Mazgaon'), (400010, 'Nagpada'), 
            (400011, 'Parel'), (400012, 'Lalbaug'), (400013, 'Dadar West'), 
            (400014, 'Dadar East'), (400015, 'Sewri'), (400016, 'Mahim'), 
            (400017, 'Dharavi'), (400018, 'Worli'), (400019, 'Chembur West'), 
            (400020, 'Churchgate'), (400021, 'Cuffe Parade'), (400022, 'Sion'), 
            (400025, 'Prabhadevi'), (400028, 'Lower Parel')
        ],
        'Central': [
            (400070, 'Ghatkopar West'), (400071, 'Ghatkopar East'), (400072, 'Vikhroli West'), 
            (400075, 'Vikhroli East'), (400076, 'Powai'), (400077, 'Mulund West'), 
            (400078, 'Chembur'), (400079, 'Govandi'), (400080, 'Bhandup West'), 
            (400081, 'Bhandup East'), (400082, 'Kanjurmarg'), (400083, 'Mulund East'), 
            (400084, 'Nahur'), (400085, 'Kurla West'), (400086, 'Kurla East'), 
            (400087, 'Chunabhatti'), (400088, 'Tilaknagar'), (400089, 'Chembur East'), 
            (400093, 'Anushakti Nagar'), (400094, 'Trombay'), (400097, 'Vidyavihar'), 
            (400098, 'Ghatkopar North')
        ],
        'Harbour': [
            (400031, 'Wadala'), (400032, 'GTB Nagar'), (400033, 'Mankhurd'), 
            (400034, 'Chembur Colony'), (400037, 'Govandi East'), (400038, 'Anik'), 
            (400039, 'Mahul'), (400040, 'Reay Road'), (400042, 'Cotton Green'), 
            (400043, 'Dockyard Road'), (400045, 'Sandhurst Road')
        ],
        'Navi': [
            (400614, 'Vashi'), (400615, 'Nerul'), (400616, 'Belapur'), 
            (400617, 'Koparkhairane'), (400618, 'Ghansoli'), (400619, 'Rabale'), 
            (400620, 'Turbhe'), (400621, 'Airoli'), (400622, 'Mahape'), 
            (400703, 'Panvel'), (400706, 'Kharghar'), (400708, 'Kamothe'), 
            (400709, 'New Panvel')
        ],
        'Thane': [
            (400601, 'Thane West'), (400602, 'Thane East'), (400603, 'Naupada'), 
            (400604, 'Kopri'), (400605, 'Wagle Estate'), (400606, 'Majiwada'), 
            (400607, 'Hiranandani Estate'), (400608, 'Ghodbunder'), (400610, 'Mira Bhayander')
        ]
    }
    
    data = []
    
    for zone, locales in zones.items():
        for pin, area in locales:
            # Population logic
            if zone == 'South': pop = np.random.randint(15000, 40000)
            elif zone == 'West': pop = np.random.randint(30000, 80000)
            elif zone == 'Central': pop = np.random.randint(25000, 60000)
            elif zone == 'Harbour': pop = np.random.randint(10000, 30000)
            elif zone == 'Navi': pop = np.random.randint(20000, 50000)
            else: pop = np.random.randint(25000, 55000)
            
            # Income tier logic
            if zone == 'South':
                income = np.random.choice(['High', 'High', 'High', 'Mid'], p=[0.75, 0, 0, 0.25]) if area != 'Dharavi' else 'Low'
            elif zone == 'West':
                income = np.random.choice(['High', 'Mid'], p=[0.6, 0.4])
            elif zone == 'Central':
                income = 'Mid'
            elif zone == 'Harbour':
                income = np.random.choice(['Low', 'Mid'], p=[0.6, 0.4])
            else:
                income = 'Mid'
                
            # Avg daily orders logic
            if income == 'High': orders = np.random.randint(200, 600)
            elif income == 'Mid': orders = np.random.randint(100, 300)
            else: orders = np.random.randint(40, 120)
                
            # Dark store & competitor count
            if area in ['Bandra West', 'Andheri West', 'Powai']: ds = np.random.randint(3, 6)
            elif orders > 300: ds = np.random.randint(1, 4)
            else: ds = np.random.choice([0, 1])
                
            if orders > 300: comp = np.random.randint(3, 7)
            elif orders > 150: comp = np.random.randint(1, 4)
            else: comp = np.random.choice([0, 1, 2])
                
            # Delivery time
            if pop / 1000 > 40: del_time = np.random.uniform(12, 22)
            else: del_time = np.random.uniform(20, 35)
                
            # Lats / Lngs
            lat = np.random.uniform(18.87, 19.25)
            lng = np.random.uniform(72.77, 73.08)
            
            data.append([pin, area, zone, pop, income, orders, ds, comp, round(del_time, 1), round(lat, 5), round(lng, 5)])
            
    # Add dummy pincodes to reach 120 if needed
    current_count = len(data)
    dummy_pins = list(range(400104, 400104 + (120 - current_count)))
    for pin in dummy_pins:
        zone = np.random.choice(list(zones.keys()))
        data.append([
            pin, f"Suburban Area {pin}", zone, 
            np.random.randint(25000, 50000), 'Mid', 
            np.random.randint(100, 200), np.random.choice([0, 1]), np.random.randint(0, 3), 
            round(np.random.uniform(15, 30), 1), round(np.random.uniform(18.87, 19.25), 5), round(np.random.uniform(72.77, 73.08), 5)
        ])
        
    df = pd.DataFrame(data, columns=[
        'pincode', 'area_name', 'zone', 'population_est', 'income_tier', 
        'avg_daily_orders', 'dark_store_count', 'competitor_count', 
        'avg_delivery_time_mins', 'pincode_lat', 'pincode_lng'
    ])
    
    df.to_csv('data/pincodes_master.csv', index=False)
    print(f"Generated {len(df)} rows in data/pincodes_master.csv")
    return df

def generate_orders_synthetic(master_df):
    """Generates 50,000 synthetic orders based on pincodes."""
    num_orders = 50000
    
    # Probabilities for pincode selection based on orders
    weights = master_df['avg_daily_orders'] / master_df['avg_daily_orders'].sum()
    selected_pincodes_idx = np.random.choice(master_df.index, size=num_orders, p=weights)
    selected_pincodes = master_df.loc[selected_pincodes_idx, 'pincode'].values
    avg_delivery = master_df.loc[selected_pincodes_idx, 'avg_delivery_time_mins'].values
    income_tiers = master_df.loc[selected_pincodes_idx, 'income_tier'].values
    
    today = datetime.now()
    dates = [today - timedelta(days=np.random.randint(0, 365)) for _ in range(num_orders)]
    
    # Hour generation
    hours = []
    for _ in range(num_orders):
        r = np.random.random()
        if r < 0.25: hours.append(np.random.randint(8, 10)) # Peak 8-9am
        elif r < 0.45: hours.append(np.random.randint(13, 15)) # Peak 1-2pm
        elif r < 0.8: hours.append(np.random.randint(19, 22)) # Peak 7-9pm
        else: hours.append(np.random.randint(0, 24))
        
    days = [d.strftime('%A') for d in dates]
    
    cats = np.random.choice(
        ['Grocery', 'Dairy/Fresh', 'Pharma', 'Household', 'Electronics/Other'], 
        size=num_orders, 
        p=[0.45, 0.20, 0.15, 0.12, 0.08]
    )
    
    values = []
    for c in cats:
        if c == 'Grocery': values.append(np.random.uniform(200, 800))
        elif c == 'Pharma': values.append(np.random.uniform(150, 500))
        elif c == 'Electronics/Other': values.append(np.random.uniform(500, 3000))
        else: values.append(np.random.uniform(100, 400))
        
    del_times = [max(5, d + np.random.normal(0, 5)) for d in avg_delivery]
    
    status = np.random.choice(['Delivered', 'Delayed', 'Cancelled'], size=num_orders, p=[0.88, 0.08, 0.04])
    
    repeat = []
    for inc in income_tiers:
        if inc == 'High': repeat.append(np.random.random() < np.random.uniform(0.6, 0.75))
        elif inc == 'Low': repeat.append(np.random.random() < np.random.uniform(0.35, 0.45))
        else: repeat.append(np.random.random() < np.random.uniform(0.45, 0.6))
        
    discounts = [v * np.random.uniform(0, 0.4) if np.random.random() > 0.5 else 0 for v in values]
    platforms = np.random.choice(['Zepto', 'Blinkit', 'Instamart'], size=num_orders, p=[0.35, 0.40, 0.25])
    
    df = pd.DataFrame({
        'order_id': [f"ORD-{str(np.random.randint(100000, 999999))}" for _ in range(num_orders)],
        'pincode': selected_pincodes,
        'order_date': [d.date() for d in dates],
        'order_hour': hours,
        'order_day_of_week': days,
        'category': cats,
        'order_value': [round(v, 2) for v in values],
        'delivery_time_mins': [round(d, 1) for d in del_times],
        'fulfillment_status': status,
        'is_repeat_customer': repeat,
        'discount_applied': [round(d, 2) for d in discounts],
        'platform': platforms
    })
    
    df.to_csv('data/orders_synthetic.csv', index=False)
    print(f"Generated {len(df)} rows in data/orders_synthetic.csv")
    return df

def generate_market_signals(master_df):
    """Generates market signals per pincode."""
    
    # Derive signals
    search_demand_index = []
    for inc, ds in zip(master_df['income_tier'], master_df['dark_store_count']):
        base = 80 if inc == 'High' else (50 if inc == 'Mid' else 30)
        base -= (ds * 5)
        search_demand_index.append(min(100, max(0, base + np.random.normal(0, 10))))
        
    unmet = np.array(search_demand_index) * master_df['population_est'].values / (master_df['dark_store_count'].values + 1)
    unmet_norm = (unmet - unmet.min()) / (unmet.max() - unmet.min()) * 100
    
    comp_rating = np.random.uniform(3.2, 4.8, size=len(master_df))
    weakness = 100 - (comp_rating * 20)
    
    yoy = []
    for zone in master_df['zone']:
        if zone in ['Navi', 'Thane']: yoy.append(np.random.uniform(25, 45))
        elif zone == 'West': yoy.append(np.random.uniform(10, 25))
        elif zone == 'South': yoy.append(np.random.uniform(-5, 10))
        else: yoy.append(np.random.uniform(5, 15))
        
    sat = (master_df['dark_store_count'].values + master_df['competitor_count'].values) / (master_df['avg_daily_orders'].values / 100)
    sat = np.clip(sat * 20, 0, 100) # Scaling for realism
    
    df = pd.DataFrame({
        'pincode': master_df['pincode'],
        'search_demand_index': [round(v, 2) for v in search_demand_index],
        'unmet_demand_score': [round(v, 2) for v in unmet_norm],
        'competitor_avg_rating': [round(v, 2) for v in comp_rating],
        'competitor_weakness_score': [round(v, 2) for v in weakness],
        'yoy_order_growth_pct': [round(v, 2) for v in yoy],
        'market_saturation_score': [round(v, 2) for v in sat],
        'last_updated': [datetime.now().date()] * len(master_df)
    })
    
    df.to_csv('data/market_signals.csv', index=False)
    print(f"Generated {len(df)} rows in data/market_signals.csv")
    return df

if __name__ == "__main__":
    print("Generating synthetic data...")
    m_df = generate_pincodes_master()
    generate_orders_synthetic(m_df)
    generate_market_signals(m_df)
    print("Data generation complete!")
