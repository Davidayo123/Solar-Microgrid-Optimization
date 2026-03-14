# ☀️ Urban Solar Microgrid Optimization: Ikeja, Lagos

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-red)
![GeoPandas](https://img.shields.io/badge/GeoPandas-Spatial_Analysis-green)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Clustering-orange)
![Status](https://img.shields.io/badge/Status-Deployed-success)

## 📌 Project Overview
This project applies geospatial data science and machine learning to estimate the solar energy generation potential of urban infrastructure. By analyzing over 11,000 building footprints in Ikeja, Lagos, and applying K-Means spatial clustering, this tool automatically designs optimized, localized solar microgrids. 

Moving beyond static analysis, this repository features an interactive **Streamlit Dashboard** that serves as a decision-support tool for urban planners. Users can dynamically adjust photovoltaic hardware constraints and machine learning parameters to instantly recalculate energy yields and visualize infrastructure changes on a live map.

## 🎛️ Interactive Dashboard Features
* **Physics Engine Simulator:** Dynamic sliders for Panel Efficiency (10%-25%) and Performance Ratios (50%-90%) allow users to simulate the ROI of different hardware grades (e.g., standard vs. premium monocrystalline panels) and environmental losses (e.g., dust, inverter inefficiency).
* **Live K-Means Tuning:** A spatial machine learning slider allows users to adjust the total number of desired microgrids ($k$), forcing the algorithm to instantly recalculate centroid placements for battery storage to minimize wiring distances.
* **Geospatial UI:** Integrates `Folium` to render an interactive map of Ikeja, plotting active microgrid hubs and allowing users to visually inspect neighborhood energy density.

## 🛠️ Technical Architecture & Workflow
1. **Infrastructure Extraction:** Queried OpenStreetMap (via `OSMnx`) to extract physical building footprints and street networks.
2. **Geospatial Transformation:** Reprojected coordinate reference systems (CRS) to UTM Zone 31N (EPSG:32631) to accurately calculate usable rooftop area in square meters using `GeoPandas`.
3. **Energy Calculation:** Integrated the NASA POWER API to fetch historical solar irradiance data.
4. **Spatial Machine Learning:** Deployed an Unsupervised Machine Learning (`KMeans`) algorithm to group 11,368 independent buildings into optimized microgrid zones, identifying the exact geometric centroid for theoretical battery placement.
5. **Web Deployment:** Wrapped the data pipeline and machine learning models into a `Streamlit` web application for real-time stakeholder interaction.

## 📊 The Data Science (Physics Applied)
The project calculates annual energy potential using the standard photovoltaic generation formula: 
$E = A \times r \times H \times PR$
* **A:** Rooftop area in m² (Calculated dynamically via Polygon geometries)
* **r:** Panel Efficiency (User-defined via dashboard)
* **H:** Annual Solar Irradiance (Sourced from NASA: 1709.64 kWh/m²/year)
* **PR:** Performance Ratio (User-defined via dashboard for system losses)

## 💻 How to Run Locally
1. Clone the repository.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
