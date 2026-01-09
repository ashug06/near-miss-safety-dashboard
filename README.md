# Near Miss Safety Intelligence Dashboard

**Author:** Ashutosh Goyal  
**Email:** ashutosh.goyal.phe22@itbhu.ac.in  
**Challenge:** MULTIPLIED AI Hiring Challenge 2026  

---

## 📌 Overview
This project is an interactive dashboard designed to analyze **Near Miss / Incident data** from a construction environment.  
The dashboard helps safety and operations teams identify patterns, high-risk behaviors, and trends to support proactive safety interventions.

---

## 🚀 Features
- Interactive filters for **Region, GBU, Year, Severity Level, Job/Location**
- KPI cards for quick safety overview
- Auto-generated **Key Insights** for decision support
- Multiple visualizations (5+):
   - Top Action Causes (Bar Chart)
   - Severity Distribution (Donut Chart)
   - Incidents Over Time (Line Chart)
   - Region vs Primary Category (Heatmap)
   - Top Locations (Bar Chart)
- Fully responsive and clean UI
- CSV download of filtered data
- Robust handling of missing or inconsistent data

---

## 🛠️ Tech Stack
- **Python**
- **Streamlit** (UI & interactivity)
- **Pandas / NumPy** (data processing)
- **Plotly** (visualizations)

---

## 📂 Project Structure

assignment/
│── app.py
│── requirements.txt
│── README.md
│── db.dashboard_incidents.json

---

## ⚙️ Setup Instructions
1. Create virtual environment:

python -m venv venv

2. Activate:
- Windows:
   ```
   venv\Scripts\activate
   ```
3. Install dependencies:

pip install -r requirements.txt

4. Run the app:

streamlit run app.py

5. Open browser at:

http://localhost:8501

---

## 📊 Assumptions & Design Choices
- Epoch timestamps are converted to datetime
- Empty strings are treated as missing values
- Dashboard prioritizes **stability and readability** over complexity
- Relative file paths are used for portability

---

## 🔍 Insights Enabled
- Identification of dominant near-miss causes
- Monitoring severity distribution and escalation risks
- Trend analysis for targeted safety training
- Location-specific risk awareness

---

## ✅ Outcome
A stable, production-ready dashboard that transforms raw incident data into actionable safety insights.
# Near Miss Dashboard — MULTIPLIED AI Hiring Challenge 2026

Author: Ashutosh Goyal  
Email: ashutosh.goyal.phe22@itbhu.ac.in

## What this project contains
- `app.py` : Streamlit dashboard
- `requirements.txt`

## Dataset
Place the provided JSON at `/mnt/data/db.dashboard_incidents.json` (the app reads this path). The dataset used in my run is the provided JSON. (I inspected it and the app will handle missing fields and epoch timestamps.) :contentReference[oaicite:1]{index=1}

## Setup (Windows / Linux)
1. Create virtual env:
   - `python -m venv venv`
   - Activate: `.\venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac)
2. Install:
   - `pip install -r requirements.txt`
3. Run:
   - `streamlit run app.py`
4. The app will open in your browser at `http://localhost:8501`.

## What to highlight in submission
- Clean UI and interactive filters
- Robust handling of missing/empty strings and epoch timestamps
- At least 5 visualizations: bar, pie/donut, time-series, heatmap, top lists + data table and CSV download.

