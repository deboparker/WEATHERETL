"""
Weather Data ETL Script
-----------------------
Source: Open-Meteo (https://open-meteo.com/) — FREE, no API key required
Fetches historical weather data between two dates and saves to CSV.

Usage:
    python fetch_weather_data.py

Requirements:
    pip install requests pandas
"""
# 1 request is to connect to api, pandas is to manipulate data and save to csv, datetime is to validate date inputs
import requests
import pandas as pd
from datetime import datetime


#2 CONFIGURATION — Edit these values as needed

LATITUDE  = 30.2672       # Austin, TX (change to your location)
LONGITUDE =  -97.7431
START_DATE = "2016-03-18"  # Format: YYYY-MM-DD
END_DATE   = "2026-03-18"  # Format: YYYY-MM-DD
OUTPUT_FILE =  "weather_data.csv"

# 3 Weather variables to extract (can add/remove as needed)
import requests

HOURLY_VARIABLES = [
    "temperature_2m",
    "relative_humidity_2m",
    "precipitation",
    "windspeed_10m",
    "weathercode"
]


#  4 VALIDATION

def validate_dates(start: str, end: str):
    fmt = "%Y-%m-%d"
    start_dt = datetime.strptime(start, fmt)
    end_dt   = datetime.strptime(end, fmt)
    if end_dt < start_dt:
        raise ValueError(f"END_DATE ({end}) must be on or after START_DATE ({start}).")
    delta = (end_dt - start_dt).days
    print(f"✅ Date range validated: {start} to {end} ({delta + 1} days)")
    return start_dt, end_dt


# 5 EXTRACT — Pull data from Open-Meteo API
def fetch_weather(lat: float, lon: float, start: str, end: str) -> dict:
    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude":   lat,
        "longitude":  lon,
        "start_date": start,
        "end_date":   end,
        "hourly":     ",".join(HOURLY_VARIABLES),
        "timezone":   "auto"
    }
    print(f"🌐 Connecting to Open-Meteo API...")
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    print(f"✅ Data received successfully (HTTP {response.status_code})")
    return response.json()

# 6 TRANSFORM — Convert JSON to structured DataFrame

def transform(data: dict) -> pd.DataFrame:
    hourly = data.get("hourly", {})
    df = pd.DataFrame(hourly)

    # ── RAW DATA AUDIT — view what API sent BEFORE any changes
    print("\n🔍 RAW DATA FROM API - BEFORE ANY CHANGES:")
    print("Column names:", df.columns.tolist())
    print(df.head(5).to_string())
    input("\n👆 This is the RAW data. Press Enter to continue...")

    # Rename time column and parse as datetime
    df.rename(columns={"time": "datetime"}, inplace=True)
    df["datetime"] = pd.to_datetime(df["datetime"])

    # Add derived columns for reporting
    df["date"] = df["datetime"].dt.date
    df["hour"] = df["datetime"].dt.hour

    # Add location metadata
    df["latitude"]  = data.get("latitude")
    df["longitude"] = data.get("longitude")
    df["timezone"]  = data.get("timezone")

    # Reorder columns
    cols = ["datetime", "date", "hour", "latitude", "longitude", "timezone"] + HOURLY_VARIABLES
    df = df[[c for c in cols if c in df.columns]]

    print(f"\n✅ Transformed {len(df):,} rows x {len(df.columns)} columns")
    return df


# LOAD — Save to CSV

def save_to_csv(df: pd.DataFrame, filepath: str):
    df.to_csv(filepath, index=False)
    print(f"💾 Data saved to: {filepath}")
    print(f"   Rows: {len(df):,} | Columns: {list(df.columns)}")


# MAIN PIPELINE

def main():
    print("\n============================")
    print("  Weather Data ETL Pipeline ")
    print("============================\n")

    # Step 1: Validate
    validate_dates(START_DATE, END_DATE)

    # Step 2: Extract
    raw_data = fetch_weather(LATITUDE, LONGITUDE, START_DATE, END_DATE)

    # Step 3: Transform
    df = transform(raw_data)

    # Step 4: Load
    save_to_csv(df, OUTPUT_FILE)

    # Step 5: Preview
    print("\n📊 Sample Data Preview:")
    print(df.head(5).to_string(index=False))
    print("\n✅ ETL pipeline complete!")

if __name__ == "__main__":
    main()
