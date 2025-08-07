
# gps_simulator.py
import time

locations = [
    (30.67, 104.06),  # Chengdu
    (30.67, 104.06),
    (30.67, 104.06),
    (31.23, 121.47),  # Spoofed move to Shanghai
    (31.23, 121.47)
]

with open("gps_data.txt", "w") as f:
    for lat, lon in locations:
        f.write(f"{lat},{lon}\n")
        f.flush()
        time.sleep(3)
