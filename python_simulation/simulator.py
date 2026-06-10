import time
import random
import os
import csv
from datetime import datetime
import requests
import pandas as pd
import matplotlib.pyplot as plt

# User Configuration Block
THINGSPEAK_WRITE_KEY = "YOUR_THINGSPEAK_WRITE_KEY"  # Replace with your actual channel write API key
DATA_FILE_PATH = os.path.join("data", "air_quality_logs.csv")
OUTPUT_PLOT_PATH = os.path.join("outputs", "aqi_historical_trend.png")

def calculate_aqi_category(aqi_value):
    """Evaluates the structural safety tier from raw metrics."""
    if aqi_value <= 50:
        return "Good", "Normal Operational Envelope"
    elif aqi_value <= 100:
        return "Moderate", "Cautionary Boundary"
    elif aqi_value <= 200:
        return "Poor", "Active Mitigation Needed"
    else:
        return "Hazardous", "CRITICAL EVACUATION ALERTS"

def run_simulation_engine(cycles=12):
    """Simulates real-world dynamic industrial emissions cycles."""
    print("[SYSTEM] Initializing Virtual IoT Air Pollution Monitoring Array...")
    
    # Initialize the data storage infrastructure directory
    if not os.path.exists("data"):
        os.makedirs("data")
        
    # Standardize column layouts for target database CSV targets
    headers = ["Timestamp", "AQI", "Temperature", "Humidity", "RawGas", "Category", "AlertStatus"]
    if not os.path.exists(DATA_FILE_PATH):
        with open(DATA_FILE_PATH, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(headers)

    # Dynamic Simulation Operational Scenarios Matrix
    scenarios = ["Normal", "Moderate Spike", "Industrial Gas Leak Leakage", "Hazardous Concentration Alert"]
    
    for cycle in range(1, cycles + 1):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # Systematically rotate through environmental states
        current_scenario = scenarios[(cycle - 1) % len(scenarios)]
        
        print(f"\n--- Simulation Cycle Layer: {cycle}/{cycles} | Mode Focus: {current_scenario} ---")
        
        if current_scenario == "Normal":
            aqi = random.uniform(15.0, 45.0)
            temperature = random.uniform(22.0, 26.0)
            humidity = random.uniform(40.0, 55.0)
            raw_gas = random.randint(200, 450)
        elif current_scenario == "Moderate Spike":
            aqi = random.uniform(65.0, 95.0)
            temperature = random.uniform(27.0, 31.0)
            humidity = random.uniform(50.0, 65.0)
            raw_gas = random.randint(500, 850)
        elif current_scenario == "Industrial Gas Leak Leakage":
            aqi = random.uniform(120.0, 185.0)
            temperature = random.uniform(32.0, 35.0)
            humidity = random.uniform(60.0, 75.0)
            raw_gas = random.randint(900, 1500)
        else: # Hazardous Concentration Alert
            aqi = random.uniform(250.0, 420.0)
            temperature = random.uniform(36.0, 42.0)
            humidity = random.uniform(70.0, 90.0)
            raw_gas = random.randint(1800, 3200)

        category, status_msg = calculate_aqi_category(aqi)
        alert_triggered = "ACTIVE" if aqi > 200 else "INACTIVE"
        
        print(f"[{timestamp}] Raw Sensor Inputs -> Temp: {temperature:.1f}°C | Humidity: {humidity:.1f}%")
        print(f"[{timestamp}] Derived Calculations -> AQI: {aqi:.1f} | Category Status Matrix: {category}")
        print(f"[{timestamp}] Action System Output -> Alert Mechanism: {alert_triggered} ({status_msg})")

        # Local Persistent Storage Operation
        with open(DATA_FILE_PATH, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, f"{aqi:.1f}", f"{temperature:.1f}", f"{humidity:.1f}", raw_gas, category, alert_triggered])
        print(f"[LOCAL] Captured metrics parsed into disk array log: {DATA_FILE_PATH}")

        # Cloud Synchronous Telemetry Transmission Task
        if THINGSPEAK_WRITE_KEY != "YOUR_THINGSPEAK_WRITE_KEY":
            try:
                cloud_url = f"https://api.thingspeak.com/update?api_key={THINGSPEAK_WRITE_KEY}"
                payload = {
                    "field1": f"{aqi:.1f}",
                    "field2": f"{temperature:.1f}",
                    "field3": f"{humidity:.1f}",
                    "field4": raw_gas,
                    "status": f"Mode: {current_scenario} | Eval: {category}"
                }
                response = requests.post(cloud_url, data=payload, timeout=5)
                if response.status_code == 200 and response.text != "0":
                    print("[CLOUD] Synchronization complete. Live dashboard node updated.")
                else:
                    print(f"[CLOUD] Warning: Payload dropped by server edge engine. Response: {response.text}")
            except Exception as e:
                print(f"[CLOUD] Critical error executing link connection: {e}")
        else:
            print("[CLOUD] Notice: Cloud streaming bypassed. Insert valid ThingSpeak API Write Key.")

        # ThingSpeak API free-tier updates require a 15-second hold window
        if cycle < cycles:
            print("[SYSTEM] Holding execution loop for 15 seconds to ensure clean communication windows...")
            time.sleep(15)

def generate_analytical_report_plots():
    """Generates rich analytical visualization reports using captured system data logs."""
    if not os.path.exists(DATA_FILE_PATH):
        print("[VISUALIZATION] Execution blocked: Source CSV files missing.")
        return

    print("\n[VISUALIZATION] Transforming raw data logs into high-resolution trend charts...")
    df = pd.read_csv(DATA_FILE_PATH)
    
    if df.empty:
        print("[VISUALIZATION] Data file contains no records.")
        return

    # Ensure output destination target folder exists
    if not os.path.exists("outputs"):
        os.makedirs("outputs")

    # Construct the comparative plot visualization dashboard
    plt.figure(figsize=(12, 6))
    plt.plot(df["Timestamp"], df["AQI"], marker='o', linestyle='-', color='crimson', label='Derived AQI Index')
    plt.axhline(y=50, color='green', linestyle='--', alpha=0.5, label='Good Upper Limit')
    plt.axhline(y=100, color='orange', linestyle='--', alpha=0.5, label='Moderate Upper Limit')
    plt.axhline(y=200, color='red', linestyle='--', alpha=0.5, label='Poor Upper Limit')
    
    plt.title("Air Quality Index (AQI) Historical Progression Trend Matrix", fontsize=14, fontweight='bold')
    plt.xlabel("Recorded System Time Steps", fontsize=10)
    plt.ylabel("Computed Index Scale Value", fontsize=10)
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend(loc='upper left')
    plt.tight_layout()
    
    plt.savefig(OUTPUT_PLOT_PATH, dpi=300)
    plt.close()
    print(f"[VISUALIZATION] Dynamic multi-axis summary graph exported to portfolio folder: {OUTPUT_PLOT_PATH}")

if __name__ == "__main__":
    # Execute default telemetry parsing loops
    run_simulation_engine(cycles=4)
    generate_analytical_report_plots()