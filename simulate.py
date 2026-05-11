# simulate.py
import sqlite3
import os
import time
from src.ingest import fetch_open_meteo, persist_raw, upsert_series
from src.rules import evaluate
from api.app import q
from notify.alert import dispatch_if_new

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "db", "weather.db")

SAMPLE_LOCATIONS = [
    ("Delhi, IN", 28.6139, 77.2090, "Asia/Kolkata"),
    ("London, UK", 51.5074, -0.1278, "Europe/London"),
    ("New York, US", 40.7128, -74.0060, "America/New_York"),
    ("Sydney, AU", -33.8688, 151.2093, "Australia/Sydney")
]

def init_db():
    """Initializes the database schema."""
    print("1. Initializing Database Schema...")
    if not os.path.exists(os.path.dirname(DB)):
        os.makedirs(os.path.dirname(DB))
        
    con = sqlite3.connect(DB)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "db", "schema.sql"), "r") as f:
        con.executescript(f.read())
    con.close()
    print("Database Initialized successfully.")

def populate_locations():
    """Adds sample locations to the database."""
    print("\n2. Populating Sample Locations...")
    con = sqlite3.connect(DB)
    cur = con.cursor()
    
    for name, lat, lon, tz in SAMPLE_LOCATIONS:
        try:
            cur.execute(
                "INSERT INTO locations(name, lat, lon, tz) VALUES (?,?,?,?)",
                (name, lat, lon, tz)
            )
            print(f"Added location: {name}")
        except sqlite3.IntegrityError:
            print(f"Location {name} already exists.")
            
    con.commit()
    con.close()

def ingest_data():
    """Fetches weather data for all locations."""
    print("\n3. Ingesting Weather Data from Open-Meteo API...")
    con = sqlite3.connect(DB)
    rows = con.execute("SELECT id, name, lat, lon, tz FROM locations").fetchall()
    con.close()
    
    for loc_id, name, lat, lon, tz in rows:
        print(f"Fetching data for {name}...")
        try:
            payload = fetch_open_meteo(lat, lon, tz)
            persist_raw(DB, loc_id, payload, "full")
            upsert_series(DB, loc_id, payload)
        except Exception as e:
            print(f"Error fetching data for {name}: {e}")
        time.sleep(1) # Be nice to the API
        
def evaluate_and_notify():
    """Runs the rule engine and sends notifications."""
    print("\n4. Running Rule Engine & Alert Dispatcher...")
    con = sqlite3.connect(DB)
    rows = con.execute("SELECT id, name FROM locations").fetchall()
    con.close()
    
    for loc_id, name in rows:
        # Get hourly and daily data
        h = q("SELECT * FROM weather_hourly WHERE location_id=? AND ts>=datetime('now') ORDER BY ts LIMIT 48", [loc_id])
        d = q("SELECT * FROM weather_daily WHERE location_id=? AND date>=date('now') ORDER BY date LIMIT 3", [loc_id])
        
        # Evaluate
        alerts = evaluate(h, d)
        
        if alerts:
            print(f"[*] Found {len(alerts)} alerts for {name}!")
            # Dispatch
            dispatched = dispatch_if_new(loc_id, alerts, db_path=DB)
            if dispatched == 0:
                print("   (Alerts were already sent recently. Skipping...)")
        else:
            print(f"[ ] No alerts triggered for {name}.")

if __name__ == "__main__":
    print("==================================================")
    print(" WEATHER FORECAST & ALERT SYSTEM - SIMULATION")
    print("==================================================")
    init_db()
    populate_locations()
    ingest_data()
    evaluate_and_notify()
    print("\n==================================================")
    print(" SIMULATION COMPLETE ")
    print("==================================================")
    print("You can now start the FastAPI backend:")
    print("  uvicorn api.app:app --reload")
