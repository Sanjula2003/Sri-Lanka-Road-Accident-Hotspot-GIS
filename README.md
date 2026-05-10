# 🚦 Sri Lanka Road Accident Hotspot GIS Intelligence System

An AI-powered geospatial intelligence dashboard developed for monitoring road accident hotspots, emergency risk zones, and accident severity prediction across Sri Lanka using GIS analytics and Machine Learning.

---

# 🌍 Live Demo

https://sri-lanka-road-accident-hotspot-gis-sanjula2003.streamlit.app/

---

# 📌 Project Overview

This project was developed as part of a GIS & AI-focused portfolio aligned with research, monitoring, and intelligent decision-support systems related to Sri Lankan national-level analytics.

The system combines:

* GIS hotspot monitoring
* Accident risk intelligence
* Interactive geospatial visualization
* Machine Learning-based severity prediction
* Emergency risk analytics
* Modern operational dashboard UI

The dashboard allows users to analyze accident trends and identify high-risk regions using Sri Lankan accident datasets.

---

# ✨ Main Features

## 📍 GIS Hotspot Mapping

Interactive geospatial visualization of Sri Lankan road accident locations using Folium maps.

## 📊 District Risk Intelligence

District-level risk score analysis based on accident frequency and casualties.

## ⚠️ Severity Analysis

Analyze accident severity patterns across different environmental conditions.

## 🧠 AI Severity Prediction

Machine Learning model predicts accident severity using:

* District
* Weather condition
* Vehicle type
* Road condition
* Casualties
* Time-based factors

## 🔎 Interactive Filtering

Dynamic filtering by:

* Severity
* Weather
* Vehicle type

## ⬇️ Downloadable Processed Data

Users can download processed accident datasets directly from the dashboard.

---

# 🛠️ Technologies Used

| Technology   | Purpose                    |
| ------------ | -------------------------- |
| Python       | Core Programming           |
| Streamlit    | Dashboard Development      |
| Pandas       | Data Processing            |
| Plotly       | Interactive Visualizations |
| Folium       | GIS Mapping                |
| Scikit-learn | Machine Learning           |
| Joblib       | Model Serialization        |

---

# 🧠 Machine Learning Model

The AI prediction module uses:

* Random Forest Classifier
* Label Encoding
* Feature Engineering
* Severity Classification

### Prediction Inputs:

* District
* Vehicle Type
* Weather
* Road Condition
* Casualties
* Hour

### Prediction Output:

* Low Severity
* Medium Severity
* High Severity

---

# 📂 Project Structure

```text
Sri-Lanka-Road-Accident-Hotspot-GIS/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── accidents.csv
│
├── models/
│   ├── accident_severity_model.pkl
│   ├── label_encoders.pkl
│   └── model_train.py
│
├── assets/
│   └── dashboard_preview.png
```

---

# ⚙️ Installation Guide

## Clone Repository

```bash
git clone https://github.com/Sanjula2003/Sri-Lanka-Road-Accident-Hotspot-GIS.git
```

## Navigate to Project

```bash
cd Sri-Lanka-Road-Accident-Hotspot-GIS
```

## Install Requirements

```bash
pip install -r requirements.txt
```

## Run Application

```bash
streamlit run app.py
```

---

# 📈 Future Improvements

* Real-time accident API integration
* Advanced GIS clustering
* Time-series forecasting
* Deep Learning risk prediction
* Live traffic integration
* National-scale accident intelligence system

---

# 👨‍💻 Developer

Sanjula Bandara
BSc (Hons) in Data Science
NSBM Green University

Focused Areas:

* Data Science
* GIS Analytics
* Machine Learning
* AI-based Monitoring Systems
* Geospatial Intelligence

---

# 📜 License

This project is developed for educational, research, and portfolio purposes.
