import streamlit as st
import pandas as pd
import numpy as np

# Set page title and layout
st.set_page_config(page_title="Hospital Bed Capacity Dashboard", layout="centered", page_icon="🏥")

st.title("🏥 Hospital Bed Capacity Dashboard")
st.markdown("Real-time monitoring of ICU, General, and Maternity wards.")

# 1. Create dummy data for 3 wards
data = {
    "Ward": ["ICU", "General Ward", "Maternity"],
    "Total Beds": [50, 150, 80],
    "Occupied Beds": [42, 112, 35],
}
df = pd.DataFrame(data)
df["Available Beds"] = df["Total Beds"] - df["Occupied Beds"]
df["Occupancy Rate (%)"] = round((df["Occupied Beds"] / df["Total Beds"]) * 100, 1)

# 3. Add a slider to filter the data
st.sidebar.header("Filter Controls")
min_occupancy = st.sidebar.slider(
    "Minimum Occupancy Rate (%)", 
    min_value=0, 
    max_value=100, 
    value=30, 
    step=5
)

# Filter dataframe based on slider
filtered_df = df[df["Occupancy Rate (%)"] >= min_occupancy]

# Summary metrics
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Wards Listed", len(filtered_df))
with col2:
    st.metric("Total Occupied Beds", int(filtered_df["Occupied Beds"].sum()) if len(filtered_df) > 0 else 0)
with col3:
    st.metric("Average Occupancy Rate", f"{round(filtered_df['Occupancy Rate (%)'].mean(), 1)}%" if len(filtered_df) > 0 else "0.0%")

# Display Table
st.subheader("Ward Details")
st.dataframe(filtered_df, use_container_width=True)

# 2. Display a bar chart of occupancy
st.subheader("Occupancy Rate by Ward")
if not filtered_df.empty:
    st.bar_chart(
        data=filtered_df,
        x="Ward",
        y="Occupancy Rate (%)",
        color="#3B82F6"
    )
else:
    st.warning("No wards match the selected occupancy filter.")
