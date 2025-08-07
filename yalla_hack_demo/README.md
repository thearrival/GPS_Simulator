
# Yalla-Hack: GPS Spoofing → Supply Chain Disruption Demo

This beginner-friendly project demonstrates how spoofed GPS data can trigger incorrect decisions in a simulated supply chain system.

## 🔧 What's Inside

- `gps_simulator.py` - Simulates spoofed GPS coordinates.
- `supply_chain_demo.py` - Streamlit app that reacts to GPS data.
- `requirements.txt` - Python dependencies.
- This README - How to run the demo.

## 🚀 Getting Started

1. **Install dependencies:**

```
pip install -r requirements.txt
```

2. **Run the GPS simulator (in one terminal):**

```
python gps_simulator.py
```

3. **Run the demo app (in another terminal):**

```
streamlit run supply_chain_demo.py
```

## 📌 What You'll See

- The GPS simulator "moves" from Chengdu to Shanghai.
- The app reacts to the fake GPS feed.
- It highlights how a location-aware system could be misled, simulating a real-world GNSS spoofing scenario.

**Project by Yalla-Hack | For educational and ethical use only.**
