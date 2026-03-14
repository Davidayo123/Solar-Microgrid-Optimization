import streamlit as st
import pandas as pd
import numpy as np
import folium
from streamlit_folium import st_folium
from sklearn.cluster import KMeans

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="AI Portfolio | David", layout="wide", page_icon="⚡")

# --- SIDEBAR NAVIGATION & CONTROLS ---
st.sidebar.title("👨‍💻 David's AI Portfolio")
project_selection = st.sidebar.selectbox(
    "Select a Project:",
    ["1. Solar Microgrid Optimizer", "2. Fraud Detection Pipeline", "3. Brand Sentiment NLP"]
)

if project_selection == "1. Solar Microgrid Optimizer":
    st.sidebar.markdown("---")
    st.sidebar.header("⚙️ Engineering Parameters")
    
    # User-controlled physics and ML parameters
    panel_efficiency = st.sidebar.slider("Panel Efficiency (r)", min_value=0.10, max_value=0.25, value=0.15, step=0.01, help="Standard panels are ~15%. Premium are ~22%.")
    perf_ratio = st.sidebar.slider("Performance Ratio (PR)", min_value=0.50, max_value=0.90, value=0.75, step=0.01, help="Accounts for system losses (heat, dust, wiring).")
    k_clusters = st.sidebar.slider("Microgrid Clusters (k)", min_value=10, max_value=200, value=114, step=1, help="Number of decentralized grids to create via K-Means.")
    
    # Constants
    annual_irradiance = 1709.64  # kWh/m2/year for Ikeja, Lagos

    # --- MAIN DASHBOARD AREA ---
    st.title("☀️ Urban Solar Microgrid Optimization: Ikeja")
    st.markdown("Transforming raw satellite footprints into actionable energy infrastructure using K-Means clustering.")

    # --- DATA LOADING (With Caching for Speed) ---
    @st.cache_data
    def load_building_data():
        """Loads pre-processed building data or generates mock data for Ikeja if missing."""
        try:
            # Replace 'ikeja_buildings.csv' with your actual saved dataset filename
            df = pd.read_csv("ikeja_buildings.csv") 
        except FileNotFoundError:
            # Generate 1,000 mock buildings centered around Ikeja if the real file isn't found
            np.random.seed(42)
            df = pd.DataFrame({
                'id': range(1000),
                'latitude': np.random.uniform(6.58, 6.62, 1000),
                'longitude': np.random.uniform(3.32, 3.36, 1000),
                'area_sqm': np.random.uniform(50, 300, 1000)
            })
        return df

    df = load_building_data()

    # --- DYNAMIC CALCULATIONS ---
    # Formula: E = A * r * H * PR
    df['annual_kwh'] = df['area_sqm'] * panel_efficiency * annual_irradiance * perf_ratio
    df['annual_mwh'] = df['annual_kwh'] / 1000

    total_mwh = df['annual_mwh'].sum()
    total_buildings = len(df)

    # --- K-MEANS CLUSTERING ---
    coords = df[['latitude', 'longitude']]
    kmeans = KMeans(n_clusters=k_clusters, random_state=42, n_init=10)
    df['cluster'] = kmeans.fit_predict(coords)
    centroids = kmeans.cluster_centers_

    # --- KPI METRICS ---
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Buildings Analyzed", f"{total_buildings:,}")
    col2.metric("Total Potential (MWh/year)", f"{total_mwh:,.2f}")
    col3.metric("Active Microgrids", f"{k_clusters}")

    st.markdown("---")

    # --- INTERACTIVE MAP ---
    st.subheader("Interactive Infrastructure Map")
    
    # Center map on Ikeja
    m = folium.Map(location=[6.6018, 3.3396], zoom_start=13, tiles="CartoDB positron")

    # Plot the microgrid centroids (Battery Storage Locations)
    for idx, center in enumerate(centroids):
        folium.CircleMarker(
            location=[center[0], center[1]],
            radius=6,
            color="red",
            fill=True,
            fill_color="red",
            fill_opacity=0.7,
            popup=f"Microgrid Hub {idx+1}"
        ).add_to(m)

    # Display the map in Streamlit
    st_folium(m, width=1200, height=600)
    
    st.info("💡 **Pro Tip:** Adjust the sliders in the left sidebar to recalculate the physics and machine learning parameters in real-time.")

elif project_selection == "2. Fraud Detection Pipeline":
    st.title("💳 Financial Fraud Detection")
    st.write("*(Dashboard UI for Project 2 goes here...)*")

elif project_selection == "3. Brand Sentiment NLP":
    st.title("📊 Multimodal Sentiment Analysis")
    st.write("*(Dashboard UI for Project 3 goes here...)*")