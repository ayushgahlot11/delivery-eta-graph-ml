import streamlit as st
import pandas as pd
from PIL import Image

# 1. Page Configuration
st.set_page_config(page_title="Delhivery Network Command Center", layout="wide")

# 2. Load Data (Cached for speed)
@st.cache_data
def load_data():
    edges_df = pd.read_csv('data/processed/graph_edges_corridors.csv')
    delays_df = pd.read_csv('data/processed/chronic_delays.csv')
    return edges_df, delays_df

edges_df, delays_df = load_data()

# 3. Sidebar UI
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/9/91/Delhivery_Logo.png", width=150)
st.sidebar.title("Network Filters")
route_filter = st.sidebar.selectbox("Filter by Route Type", ["All", "Carting", "FTL"])
time_filter = st.sidebar.selectbox("Filter by Time of Day", ["All", "Morning", "Afternoon", "Evening", "Night"])

# Apply Filters
filtered_delays = delays_df.copy()
if route_filter != "All":
    filtered_delays = filtered_delays[filtered_delays['route_type'] == route_filter]
if time_filter != "All":
    filtered_delays = filtered_delays[filtered_delays['time_window'] == time_filter]

# 4. Main Dashboard Header
st.title("Network Operations Command Center")
st.markdown("Live monitoring of structural logistics bottlenecks, SLA breach risks, and graph-based network health.")

# 5. Top-Level KPI Metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Transit Corridors", len(edges_df))
col2.metric("Critical Chokepoint Corridors", len(filtered_delays), delta="SLA Risk > 20%", delta_color="inverse")
col3.metric("Highest Delay Ratio", f"{delays_df['delay_ratio'].max():.2f}x", help="Actual time vs OSRM time")
col4.metric("Avg OSRM Deviation", f"+{(delays_df['delay_ratio'].mean() - 1) * 100:.1f}%")

st.markdown("---")

# 6. Content Tabs
tab1, tab2 = st.tabs(["High-Risk Corridors", "Network Topology"])

with tab1:
    st.subheader("Actionable Delay Audit")
    st.markdown("These specific hub-to-hub connections are currently operating at severe delay ratios. Prioritize these for fleet allocation shifts (FTL to Carting).")
    
    # Clean up the dataframe for the viewer
    display_df = filtered_delays[['source_center', 'destination_center', 'route_type', 'time_window', 'median_distance', 'delay_ratio']]
    display_df.columns = ['Source Hub', 'Destination Hub', 'Vehicle Type', 'Time Window', 'Distance (km)', 'Delay Risk Ratio']
    
    st.dataframe(display_df.style.background_gradient(subset=['Delay Risk Ratio'], cmap='Reds'), height=400, use_container_width=True)

with tab2:
    st.subheader("Structural Bottleneck Map")
    st.markdown("Force-directed graph highlighting the most severely delayed nodes. Highly centralized nodes (like Gurgaon Bilaspur) act as primary congestion attractors.")
    
    # Load the image we generated in Phase 2
    try:
        img = Image.open('reports/figures/network_bottlenecks.png')
        st.image(img, use_container_width=True)
    except Exception as e:
        st.warning("Run Notebook 02 first to generate the network map.")

# 7. Footer
st.sidebar.markdown("---")
st.sidebar.markdown("**Graph Intelligence Powered by Node2Vec and XGBoost**")