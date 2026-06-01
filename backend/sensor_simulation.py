import time
import random
import csv
import os
from datetime import datetime
from threading import Thread
from flask import Flask, jsonify
from flask_cors import CORS

# --- FLASK CONFIGURATION ---
app = Flask(__name__)
CORS(app)  # Allows the HTML file to make cross-origin requests without security blocks

# Global variables shared between the simulator and the API
current_data = {
    "timestamp": "",
    "temp": 24.0,
    "hum": 60.0,
    "motion": False
}

@app.route('/api/sensors', methods=['GET'])
def get_sensors():
    """API Route called by the HTML Dashboard every 2 seconds"""
    return jsonify(current_data)

def run_flask():
    """Function to launch Flask in the background"""
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)


# --- SIMULATION & LOGGING CONFIGURATION ---
CSV_FILE = "sensor_log.csv"

def init_csv():
    """Creates the CSV file with headers if it doesn't exist"""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "Temperature (°C)", "Humidity (%)", "Motion Detected"])

def sensor_simulator_loop():
    """Main loop generating data, printing to terminal, and saving to CSV"""
    init_csv()
    
    while True:
        # 1. Generate realistic variations
        current_data["timestamp"] = datetime.now().strftime("%H:%M:%S")
        current_data["temp"] = round(current_data["temp"] + random.uniform(-0.4, 0.4), 2)
        current_data["hum"] = round(current_data["hum"] + random.uniform(-0.8, 0.8), 2)
        
        # Logical boundaries
        current_data["temp"] = max(15.0, min(38.0, current_data["temp"]))
        current_data["hum"] = max(30.0, min(85.0, current_data["hum"]))
        
        # 20% chance of detecting motion
        current_data["motion"] = random.random() > 0.80
        motion_str = "✅ YES" if current_data["motion"] else "❌ NO"

        # 2. Stylized terminal output
        print("\033[H\033[J", end="") 
        print("=========================================")
        print("      🚀 DECODELABS - IoT SYSTEM         ")
        print("=========================================")
        print(f"  🌡️ Temperature : {current_data['temp']} °C")
        print(f"  💧 Humidity    : {current_data['hum']} %")
        print(f"  👁️ Motion      : {motion_str}")
        print("-----------------------------------------")
        
        # 3. Save to CSV file
        with open(CSV_FILE, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([
                current_data["timestamp"], 
                current_data["temp"], 
                current_data["hum"], 
                "YES" if current_data["motion"] else "NO"
            ])
        
        print(f"✅ Data appended to: {CSV_FILE}")
        print("=========================================")
        
        time.sleep(2)

# --- SCRIPT ENTRY POINT ---
if __name__ == '__main__':
    # 1. Start Flask server in a separate background thread
    flask_thread = Thread(target=run_flask)
    flask_thread.daemon = True  # Allows the thread to exit cleanly when the script is stopped
    flask_thread.start()
    
    time.sleep(1)  # Brief pause to let the server initialize
    
    # 2. Start the simulation loop on the main thread
    try:
        sensor_simulator_loop()
    except KeyboardInterrupt:
        print("\n👋 IoT Simulation stopped cleanly.")