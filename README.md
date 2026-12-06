# sahulat-bookings-dashboard
Sahulat Bookings Dashboard - Data Cleaning (IQR Outlier Removal) + Streamlit Dashboard with Charts &amp; Insights
# Sahulat Bookings Dashboard

Sahulat Bookings Dashboard - Data Cleaning (IQR Outlier Removal) + Streamlit Dashboard with Charts & Insights

## Live Demo
Streamlit App: https://sahulat-bookings-dashboard.streamlit.app/

## How to Run
1. pip install -r requirements.txt
2. streamlit run app.py

## What I Did
1. Data Cleaning: Removed duplicates, fixed Area names (e.g. Korangi, korangi merged as one), filled missing Prices, removed outliers using IQR method.
2. Dashboard: Built a Streamlit dashboard with 3 Charts (Bar, Pie, Line) + KPIs + Live Map.
3. Filters: Added Area and Service filters.

## Before vs After Cleaning
- Before: 500 rows (with duplicates + outliers)
- After: Cleaned data saved in `bookings_cleaned.csv`

## Test Cases
1. Normal: Selected Korangi - correct chart shown - PASSED
2. Invalid: Entered wrong Area - showed empty result, no error - PASSED
3. Edge: Blank filter - showed full data - PASSED

## AI Declaration
I used AI assistance for code debugging and README / slide design. All data cleaning logic, testing and dashboard ideas are my own work. I can explain every line of my code.
