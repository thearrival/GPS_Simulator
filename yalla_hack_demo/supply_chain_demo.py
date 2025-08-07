
# supply_chain_demo.py
import streamlit as st
import time
from pathlib import Path

st.set_page_config(page_title="Yalla-Hack: GPS Spoofing Demo", layout="centered")

st.title("📍 Yalla-Hack: GPS Spoofing → Supply Chain Disruption Demo")
st.markdown("This demo shows how spoofed GPS data can trigger flawed decisions in a supply chain system.")

file_path = Path("gps_data.txt")

if not file_path.exists():
    st.warning("Waiting for GPS data... Please start gps_simulator.py")
else:
    st.subheader("🚚 Live GPS Feed")
    placeholder = st.empty()
    while True:
        with open(file_path, "r") as f:
            lines = f.readlines()
        if lines:
            lat, lon = map(float, lines[-1].strip().split(","))
            with placeholder.container():
                st.write(f"**Current GPS Coordinates:** {lat}, {lon}")
                if (lat, lon) == (30.67, 104.06):
                    st.success("Truck is in Chengdu — Too early for unloading.")
                elif (lat, lon) == (31.23, 121.47):
                    st.error("ALERT: Unexpected Arrival at Shanghai — Supply chain misalignment!")
                else:
                    st.warning("Unknown location.")
        time.sleep(3)
