# Weather Forecast & Alert Application

## Project Overview
This project is an end-to-end automated Weather Forecast & Alert Application. It fetches real-time and forecast weather for a chosen city, computes risk alerts (such as rain, heat, high wind), serves the results via a FastAPI, and displays them dynamically in a Next.js dashboard. 

## Problem Statement
Relying on generic weather apps often misses the point for businesses or operations that need immediate, localized alerts based on customized thresholds. This project automates the ingestion, caching, rule-based evaluation, and dissemination of critical weather alerts.

## Industry Relevance
Logistics, agriculture, energy, travel, and public safety teams rely on reliable short-term forecasts and automated alerts to plan operations, protect assets, and reduce downtime. This project simulates the systems built by Data Engineers and Backend Developers for these exact scenarios.

## Features
- **API Integration:** Fetches data from the Open-Meteo API.
- **Automated Rule Engine:** Checks customizable thresholds for Rain, Heat, High Wind, and UV Index.
- **FastAPI Backend:** Clean RESTful APIs serving both cached weather data and calculated alerts.
- **Database Driven:** Uses SQLite for easy local storage and high portability.
- **Modern Dashboard:** Next.js frontend with dynamic charts and maps.
- **Simulation Mode:** Pre-built `simulate.py` to demonstrate the full end-to-end functionality without external UI.

## Tech Stack
- **Backend:** Python 3.11, FastAPI, httpx
- **Database:** SQLite3
- **Frontend:** Next.js (React), TailwindCSS, Recharts
- **Automation:** Python Scheduler / Cron jobs

## Folder Structure
Please refer to the `docs/` folder for comprehensive documentation, including detailed architecture and folder structure breakdowns.

## API Setup Instructions
1. We use the **Open-Meteo API** which requires NO API keys!
2. Simply install the requirements, run the simulation, and you're good to go.

## How to Run

### 1. Setup Backend
```bash
python -m venv .venv
source .venv/Scripts/activate # On Windows
pip install -r requirements.txt
```

### 2. Run Simulation (Populates DB and tests logic)
```bash
python simulate.py
```

### 3. Start FastAPI Server
```bash
uvicorn api.app:app --reload
```
View APIs at: `http://localhost:8000/docs`

### 4. Start Next.js Dashboard
```bash
cd apps/web
npm install
npm run dev
```
Open `http://localhost:3000`

## Learning Outcomes
By completing this project, you've demonstrated a robust understanding of:
- **API Integrations** & **Data Caching**
- **System Architecture** & **Modular Design**
- **Rule Engines** for complex condition checking
- **Full-Stack Development** with Python and React
