import streamlit as st
import pandas as pd
import time

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(page_title="🌫️ Live Pollution Dashboard", layout="wide")
st.title("🌫️ Live Pollution Dashboard")
st.markdown("""
This dashboard shows **real-time pollution metrics** using your Air Quality CSV dataset.
Metrics update live, along with charts and a recent table of data.
""")

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("Air Quality.csv")

# Drop empty columns (your CSV has trailing empty columns)
df = df.dropna(axis=1, how='all')

# Show available columns
#st.write("Columns detected in dataset:", df.columns.tolist())

# Placeholder for dynamic updates
placeholder = st.empty()

# -----------------------------
# Select key columns to visualize
# -----------------------------
metrics_cols = ['CO(GT)', 'NMHC(GT)', 'C6H6(GT)', 'NOx(GT)', 'NO2(GT)', 'PT08.S5(O3)']

# -----------------------------
# Live Streaming Simulation
# -----------------------------
for i in range(len(df)):
    live_df = df.iloc[:i+1]        # Take all rows up to current iteration
    latest = live_df.iloc[-1]      # Latest row for metrics

    with placeholder.container():
        # -----------------------------
        # Metrics Columns
        # -----------------------------
        cols = st.columns(len(metrics_cols))
        for idx, col_name in enumerate(metrics_cols):
            value = latest[col_name]
            # Convert to string and handle invalid values
            try:
                value = float(value)
            except:
                value = "N/A"
            cols[idx].metric(col_name, f"{value}")

        # -----------------------------
        # Line Chart for metrics
        # -----------------------------
        st.line_chart(live_df[metrics_cols])

        # -----------------------------
        # Last 5 rows table
        # -----------------------------
        st.subheader("📋 Recent Data")
        st.dataframe(live_df.tail(5))

    # Wait 1 second before next update
    time.sleep(1)
