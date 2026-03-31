# 🌦️ WEATHERETL

## Overview
An end-to-end ETL (Extract, Transform, Load) pipeline that pulls real-time 
weather data for Austin, TX using the Open-Meteo API, transforms it using 
Python and pandas, and loads it into Power BI for visual analysis.

This project was built as part of my data analytics portfolio to demonstrate 
skills in API integration, data wrangling, and dashboard development.

---

## 🛠️ Tools & Technologies
- **Python** — ETL pipeline scripting
- **Open-Meteo API** — Free weather data source (no API key required)
- **pandas** — Data transformation and cleaning
- **Power BI** — Dashboard and visualization
- **VS Code** — Development environment

---

## 📊 What the Dashboard Shows
- March temperature trends for Austin, TX
- Overlapping area charts comparing two five-year ranges:
  - 2016–2020
  - 2021–2025
- Temperature data converted from Celsius to Fahrenheit

---

## 🔄 ETL Process
1. **Extract** — Pulls historical weather data from the Open-Meteo API
2. **Transform** — Cleans, converts, and structures data using pandas
3. **Load** — Exports a CSV file ready for Power BI ingestion

---

## 📁 Project Files
| File | Description |
|------|-------------|
| `weather_etl.py` | Main ETL pipeline script |
| `austin_weather.csv` | Exported data loaded into Power BI |

---

## 👤 Author
**Debo Parker** — Data Analytics Graduate Student | U.S. Air Force Veteran  
Austin, TX
