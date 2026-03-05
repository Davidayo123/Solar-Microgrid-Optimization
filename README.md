# ☀️ Urban Solar Microgrid Optimization: Ikeja, Lagos

!\[Python](https://img.shields.io/badge/Python-3.10%2B-blue)
!\[GeoPandas](https://img.shields.io/badge/GeoPandas-Spatial\_Analysis-green)
!\[Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Clustering-orange)
!\[Status](https://img.shields.io/badge/Status-Phase%201%20Complete-success)

## 📌 Project Overview

This project applies geospatial data science and machine learning to estimate the solar energy generation potential of urban infrastructure. By analyzing over 11,000 building footprints in Ikeja, Lagos, and applying K-Means spatial clustering, this tool automatically designs optimized, localized solar microgrids.

This repository demonstrates an end-to-end workflow from raw spatial data extraction to unsupervised machine learning and interactive web visualization.

## 🛠️ Technical Architecture \& Workflow

1. **Infrastructure Extraction:** Queried OpenStreetMap (via `OSMnx`) to extract physical building footprints and street networks.
2. **Geospatial Transformation:** Reprojected coordinate reference systems (CRS) to UTM Zone 31N (EPSG:32631) to accurately calculate usable rooftop area in square meters using `GeoPandas`.
3. **Energy Calculation:** Integrated the NASA POWER API to fetch historical solar irradiance data. Applied photovoltaic engineering formulas to calculate the Megawatt-hour (MWh) potential for each building.
4. **Spatial Machine Learning:** Deployed a K-Means clustering algorithm to group 11,368 independent buildings into 114 optimized microgrid zones, identifying the exact geometric centroid for theoretical battery storage placement.
5. **Interactive Visualization:** Built a localized heat map using `Folium` to visually communicate energy yields to stakeholders.

## 📊 The Data Science (Physics Applied)

The project calculates annual energy potential using the standard photovoltaic generation formula:
`E = A \* r \* H \* PR`

* **A:** Rooftop area in m² (Calculated via Polygon geometries)
* **r:** Panel Efficiency (Assumed 15%)
* **H:** Annual Solar Irradiance (Sourced from NASA: 1709.64 kWh/m²/year)
* **PR:** Performance Ratio (Assumed 0.75 for system losses)

## 🚀 Future Scope (Phase 2)

The next phase of this architecture involves moving from supply mapping to demand forecasting:

* Implement **Agent-Based Simulation** to model realistic household energy consumption within these newly clustered grids.
* Build a hybrid **TE-GRU and LightGBM** forecasting model to predict the net energy balance (Generation vs. Consumption) across time-series data.

## 👨‍💻 Author

**David**
*Data Scientist and Machine learning Engineer*

