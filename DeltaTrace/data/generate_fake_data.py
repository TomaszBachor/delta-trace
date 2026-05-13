# Fake ACC Telemetry Generator

# Poniższy skrypt generuje:

# * `lap1.csv`
# * `lap2.csv`

# Dane są bardziej realistyczne niż losowe wartości:

# * na prostych throttle = 100 i brake = 0
# * przed zakrętem mocne hamowanie
# * w zakręcie duży steering
# * na wyjściu throttle stopniowo rośnie

# ---

## generate_fake_data.py


import pandas as pd

lap1_data = []
lap2_data = []

# =========================
# LAP 1 (faster lap)
# =========================

lap_time = 0.0

for distance in range(0, 1000, 10):

    # Long straight
    if distance < 200:
        speed = 220 + distance * 0.08
        throttle = 100
        brake = 0
        steering = 0

    # Heavy braking
    elif distance < 280:
        speed = 235 - (distance - 200) * 1.6
        throttle = 0
        brake = 95
        steering = 5

    # Corner
    elif distance < 380:
        speed = 95 + (distance - 280) * 0.15
        throttle = 20
        brake = 5
        steering = 25

    # Exit
    elif distance < 500:
        speed = 110 + (distance - 380) * 0.7
        throttle = 75
        brake = 0
        steering = 10

    # Medium straight
    elif distance < 700:
        speed = 180 + (distance - 500) * 0.2
        throttle = 100
        brake = 0
        steering = 0

    # Medium braking
    elif distance < 760:
        speed = 220 - (distance - 700) * 1.3
        throttle = 0
        brake = 85
        steering = -5

    # Chicane
    elif distance < 860:
        speed = 120
        throttle = 35
        brake = 10
        steering = -30

    # Final sector
    else:
        speed = 130 + (distance - 860) * 0.6
        throttle = 90
        brake = 0
        steering = 3

    delta_time = 10 / (speed / 3.6)
    lap_time += delta_time

    lap1_data.append({
        "distance": distance,
        "speed": round(speed, 2),
        "throttle": throttle,
        "brake": brake,
        "steering": steering,
        "lap_time": round(lap_time, 2),
        "lap": 1
    })

# =========================
# LAP 2 (slower lap)
# =========================

lap_time = 0.0

for distance in range(0, 1000, 10):

    # Long straight
    if distance < 200:
        speed = 215 + distance * 0.07
        throttle = 100
        brake = 0
        steering = 0

    # Earlier braking
    elif distance < 300:
        speed = 228 - (distance - 200) * 1.5
        throttle = 0
        brake = 100
        steering = 8

    # Slower corner
    elif distance < 400:
        speed = 85 + (distance - 300) * 0.1
        throttle = 10
        brake = 10
        steering = 30

    # Slower exit
    elif distance < 520:
        speed = 95 + (distance - 400) * 0.55
        throttle = 60
        brake = 0
        steering = 12

    # Medium straight
    elif distance < 700:
        speed = 165 + (distance - 520) * 0.22
        throttle = 100
        brake = 0
        steering = 0

    # Earlier braking
    elif distance < 780:
        speed = 210 - (distance - 700) * 1.2
        throttle = 0
        brake = 90
        steering = -7

    # Chicane
    elif distance < 880:
        speed = 105
        throttle = 25
        brake = 15
        steering = -35

    # Final sector
    else:
        speed = 120 + (distance - 880) * 0.5
        throttle = 80
        brake = 0
        steering = 5

    delta_time = 10 / (speed / 3.6)
    lap_time += delta_time

    lap2_data.append({
        "distance": distance,
        "speed": round(speed, 2),
        "throttle": throttle,
        "brake": brake,
        "steering": steering,
        "lap_time": round(lap_time, 2),
        "lap": 2
    })

# =========================
# SAVE CSV
# =========================

lap1_df = pd.DataFrame(lap1_data)
lap2_df = pd.DataFrame(lap2_data)

lap1_df.to_csv("lap1.csv", index=False)
lap2_df.to_csv("lap2.csv", index=False)

print("CSV files generated successfully!")


## Jak uruchomić

# W terminalu:

# ```bash
# python generate_fake_data.py
# ```

# Po uruchomieniu pojawią się:

# ```text
# lap1.csv
# lap2.csv
# ```

# ---

## Co można później zrobić

# * compare laps
# * delta trace
# * corner analysis
# * brake zone analysis
# * throttle application analysis
# * fastest sector detection
# * telemetry overview
