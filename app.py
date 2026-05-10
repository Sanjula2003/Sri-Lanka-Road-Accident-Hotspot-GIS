import streamlit as st
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium
import joblib

st.set_page_config(
    page_title="Sri Lanka Road Accident Hotspot GIS",
    page_icon="🚦",
    layout="wide"
)

# -----------------------------
# Sample Sri Lankan accident data

# -----------------------------


df = pd.read_csv("data/accidents.csv")

model = joblib.load("models/accident_severity_model.pkl")

label_encoders = joblib.load("models/label_encoders.pkl")

df["date"] = pd.to_datetime(df["date"])

df["month"] = df["date"].dt.month_name()

df["hour"] = pd.to_datetime(df["time"]).dt.hour



# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>
            
.stApp {
    background-color: #0B1120;
    color: white;
}

.main {
    background-color: #0E1117;
}
            
button[data-baseweb="tab"] {
    background-color: #111827 !important;
    color: white !important;
    border-radius: 20px !important;
    border: 1px solid #374151 !important;
    margin: 3px !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    background-color: #2563eb !important;
    color: white !important;
    border: 1px solid #60a5fa !important;
}            
            
/* Sidebar mobile fix */
@media (max-width: 768px) {
    section[data-testid="stSidebar"] {
        width: 230px !important;
        min-width: 230px !important;
        max-width: 230px !important;
    }

    section[data-testid="stSidebar"] * {
        font-size: 13px !important;
    }

    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        font-size: 18px !important;
    }

    section[data-testid="stSidebar"] .stMultiSelect {
        max-width: 190px !important;
    }
}
            
            
.metric-card {
    background: linear-gradient(135deg, #1f2937, #111827);
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #374151;
    margin-bottom: 18px;   /* important for mobile gap */
}

/* Mobile responsive fix */
@media (max-width: 768px) {
    .metric-card {
        margin-bottom: 16px !important;
        padding: 18px !important;
        border-radius: 14px !important;
    }

    .metric-card h3 {
        font-size: 15px !important;
    }

    .metric-card h2 {
        font-size: 28px !important;
    }
}
            
[data-testid="stMetricValue"] {
    color: white;
}

.kpi-card {
    background: #111827;
    padding: 22px;
    border-radius: 15px;
    min-height: 150px;
    border: 1px solid #1f2937;
}

div[data-testid="stAlert"] {
    background-color: #0f172a;
    color: white;
    border: 1px solid #1e40af;
}            
            
.title-text {
    font-size: 34px;
    font-weight: 800;
    color: white;
}
.subtitle-text {
    font-size: 16px;
    color: #cbd5e1;
}
            
.stDownloadButton > button {
    background-color: #1f2937 !important;
    color: white !important;
    border: 1px solid #374151 !important;
    border-radius: 8px !important;
    padding: 10px 18px !important;
    font-weight: 600 !important;
}
            
.stButton > button {
    background-color: #1f2937 !important;
    color: white !important;
    border: 1px solid #374151 !important;
    border-radius: 8px !important;
    padding: 10px 18px !important;
    font-weight: 600 !important;
}
            
.stButton > button:hover {
    background-color: #2563eb !important;
    color: white !important;
    border: 1px solid #2563eb !important;
}

[data-testid="stDataFrame"] {
    background-color: #111827 !important;
    border: 1px solid #374151 !important;
    border-radius: 12px !important;
}

[data-testid="stDataFrame"] div {
    color: white !important;
}

.stDownloadButton > button:hover {
    background-color: #2563eb !important;
    color: white !important;
    border: 1px solid #2563eb !important;
}
            
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Header
# -----------------------------
st.markdown("""
<div style="
    background: linear-gradient(135deg, #111827, #1f2937);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #374151;
">

<h1 style='color:white; margin-bottom:5px;'>
    🚦 Sri Lanka Road Accident Hotspot GIS Intelligence System
</h1>

<p style='color:#cbd5e1; font-size:17px;'>
    AI-powered geospatial intelligence dashboard for monitoring accident hotspots,
    fatality trends, and emergency risk zones across Sri Lanka.
</p>

<p style='color:#9ca3af; font-size:14px;'>
    Developed by Sanjula Bandara | Data Science Undergraduate 
</p>

</div>
""", unsafe_allow_html=True)



st.divider()

# -----------------------------
# Sidebar Filters
# -----------------------------


selected_severity = st.sidebar.pills(
    "Severity Level",
    options=list(df["severity"].unique()),
    default=list(df["severity"].unique()),
    selection_mode="multi"
)

selected_weather = st.sidebar.pills(
    "Weather Condition",
    options=list(df["weather"].unique()),
    default=list(df["weather"].unique()),
    selection_mode="multi"
)

selected_vehicle = st.sidebar.pills(
    "Vehicle Type",
    options=list(df["vehicle_type"].unique()),
    default=list(df["vehicle_type"].unique()),
    selection_mode="multi"
)

filtered_df = df[
    (df["severity"].isin(selected_severity)) &
    (df["weather"].isin(selected_weather)) &
    (df["vehicle_type"].isin(selected_vehicle))
]

# -----------------------------
# KPI Section
# -----------------------------
total_accidents = len(filtered_df)

total_fatal = len(filtered_df[filtered_df["severity"] == "High"])

district_counts = filtered_df["district"].value_counts()

highest_district = district_counts.idxmax() if not district_counts.empty else "N/A"
avg_fatal_rate = round((total_fatal / total_accidents) * 100, 2)

k1, k2, k3, k4 = st.columns(4, gap="medium")

with k1:
    st.markdown(f"""
    <div class='kpi-card'>
        <h4 style='color:#9ca3af'>Total Accidents</h4>
        <h2 style='color:white'>{total_accidents:,}</h2>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class='kpi-card'>
        <h4 style='color:#9ca3af'>Fatal Accidents</h4>
        <h2 style='color:#ef4444'>{total_fatal:,}</h2>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class='kpi-card'>
        <h4 style='color:#9ca3af'>Highest Risk District</h4>
        <h2 style='color:#facc15'>{highest_district}</h2>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class='kpi-card'>
        <h4 style='color:#9ca3af'>Fatal Accident Rate</h4>
        <h2 style='color:#38bdf8'>{avg_fatal_rate}%</h2>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# -----------------------------
# Dashboard Charts
# -----------------------------
left_col, right_col = st.columns([1.2, 1])

with left_col:
    st.subheader("📍 Accident Hotspot Map")

    m = folium.Map(location=[7.8731, 80.7718], zoom_start=7, tiles="CartoDB dark_matter")

    for _, row in filtered_df.iterrows():
        folium.CircleMarker(
            location=[row["latitude"], row["longitude"]],
            radius=8,
            popup=f"""
            <b>{row['district']}</b><br>
            Vehicle Type: {row['vehicle_type']}<br>
            Weather: {row['weather']}<br>
            Road Condition: {row['road_condition']}<br>
            Casualties: {row['casualties']}<br>
            Severity: {row['severity']}
            """,
            tooltip=row["district"],
            color="red",
            fill=True,
            fill_opacity=0.7
        ).add_to(m)

    st_folium(m, use_container_width=True, height=500)

with right_col:
    st.subheader("📊 District-wise Accident Count")

    district_chart = (
    filtered_df["district"]
    .value_counts()
    .reset_index()
    )

    district_chart.columns = ["district", "accident_count"]

    fig_bar = px.bar(
        district_chart.sort_values("accident_count", ascending=True),
        x="accident_count",
        y="district",
        orientation="h",
        text="accident_count",
        title="Accidents by District"
    )
    fig_bar.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0b1220",
    plot_bgcolor="#0b1220",
    font=dict(color="white"),

    title=dict(
        text="Accidents by District",
        font=dict(color="white", size=20)
    ),

    xaxis=dict(
        title="Number of Accidents",
        title_font=dict(color="white"),
        tickfont=dict(color="white"),
        gridcolor="#374151",
        zerolinecolor="#374151"
    ),

    yaxis=dict(
        title="District",
        title_font=dict(color="white"),
        tickfont=dict(color="white"),
        gridcolor="#374151",
        zerolinecolor="#374151"
    )
)
    st.plotly_chart(fig_bar, use_container_width=True)

# -----------------------------
# Severity Chart
# -----------------------------
st.subheader("⚠️ Severity Distribution")

severity_chart = (
    filtered_df["severity"]
    .value_counts()
    .reset_index()
)

severity_chart.columns = ["severity", "count"]

fig_pie = px.pie(
    severity_chart,
    names="severity",
    values="count",
    hole=0.45,
    title="Accident Distribution by Severity"
)
fig_pie.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0b1220",
    plot_bgcolor="#0b1220",
    font=dict(color="white"),
    title=dict(
        text="Accident Distribution by Severity",
        font=dict(color="white", size=18)
    ),
    legend=dict(
        font=dict(color="white"),
        bgcolor="rgba(0,0,0,0)"
    )
)

fig_pie.update_traces(
    textfont_color="white",
    marker=dict(line=dict(color="#0b1220", width=2))
)
st.plotly_chart(fig_pie, use_container_width=True)


# -----------------------------
# Hourly Chart
# -----------------------------

st.subheader("🕒 Accident Distribution by Hour")

hourly_data = filtered_df.groupby("hour").size().reset_index(name="count")

fig_hour = px.line(
    hourly_data,
    x="hour",
    y="count",
    markers=True,
    title="Peak Accident Hours"
)

fig_hour.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0b1220",
    plot_bgcolor="#0b1220",
    font=dict(color="white")
)

st.plotly_chart(fig_hour, use_container_width=True)

# -----------------------------
# District Risk Chart Chart
# -----------------------------


st.subheader("🚨 District Risk Intelligence")

district_risk = (
    filtered_df.groupby("district")
    .agg(
        total_accidents=("district", "count"),
        total_casualties=("casualties", "sum")
    )
    .reset_index()
)

district_risk["risk_score"] = (
    district_risk["total_accidents"] * 2 +
    district_risk["total_casualties"] * 3
)

district_risk = district_risk.sort_values(
    "risk_score",
    ascending=False
)

fig_risk = px.bar(
    district_risk,
    x="district",
    y="risk_score",
    color="risk_score",
    text="risk_score",
    title="District Risk Score Analysis"
)

fig_risk.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0b1220",
    plot_bgcolor="#0b1220",
    font=dict(color="white")
)

st.plotly_chart(fig_risk, use_container_width=True)

# -----------------------------
# Emergency Hotspot Table
# -----------------------------

st.subheader("🚑 Emergency Priority Zones")

priority_table = district_risk[
    ["district", "total_accidents", "total_casualties", "risk_score"]
].reset_index(drop=True)

styled_table = (
    priority_table.style
    .hide(axis="index")
    .map(
        lambda v: (
            "background-color:#7f1d1d;color:white;font-weight:bold;"
            if v >= 30 else
            "background-color:#b91c1c;color:white;font-weight:bold;" 
            if v >= 20 else
            "background-color:#dc2626;color:white;font-weight:bold;"
            if v >= 10 else
            "background-color:#1f2937;color:white;font-weight:bold;"
        ),
        subset=["risk_score"]
    )
    .set_table_styles([
        {
            "selector": "thead th",
            "props": [
                ("background-color", "#1f2937"),
                ("color", "white"),
                ("border", "1px solid #374151"),
                ("font-size", "14px"),
                ("text-align", "center")
            ]
        },
        {
            "selector": "tbody td",
            "props": [
                ("background-color", "#111827"),
                ("color", "white"),
                ("border", "1px solid #374151"),
                ("font-size", "14px"),
                ("padding", "10px")
            ]
        }
    ])
)

st.markdown(
    styled_table.to_html(),
    unsafe_allow_html=True
)

# -----------------------------
# Smart Insight Section
# -----------------------------
st.subheader("🧠 AI Smart GIS Insight")

highest_risk = district_risk.iloc[0]

st.success(
    f"""
    🚨 {highest_risk['district']} is currently identified as the highest emergency-risk district.

    • Total Recorded Accidents: {highest_risk['total_accidents']}
    • Total Casualties: {highest_risk['total_casualties']}
    • Calculated Risk Score: {highest_risk['risk_score']}

    Recommendation:
    Increase traffic monitoring, deploy emergency response units,
    and prioritize road safety enforcement in this region.
    """
)
# -----------------------------
# Download Section
# -----------------------------

st.subheader("⬇️ Download Processed Dataset")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV Dataset",
    data=csv,
    file_name="processed_sri_lanka_accident_hotspots.csv",
    mime="text/csv"
)





st.markdown("---")

st.subheader("🚨 AI Accident Severity Prediction")

st.markdown(
    "Predict accident severity using machine learning and geospatial risk factors."
)

col1, col2 = st.columns(2)

with col1:
    pred_district = st.selectbox(
        "Select District",
        df["district"].unique()
    )

    pred_vehicle = st.selectbox(
        "Vehicle Type",
        df["vehicle_type"].unique()
    )

    pred_weather = st.selectbox(
        "Weather Condition",
        df["weather"].unique()
    )

with col2:
    pred_road = st.selectbox(
        "Road Condition",
        df["road_condition"].unique()
    )

    pred_casualties = st.slider(
        "Number of Casualties",
        1,
        10,
        2
    )

    pred_hour = st.slider(
        "Accident Hour",
        0,
        23,
        18
    )

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict Severity"):

    input_data = pd.DataFrame({
        "district": [
            label_encoders["district"].transform([pred_district])[0]
        ],
        "vehicle_type": [
            label_encoders["vehicle_type"].transform([pred_vehicle])[0]
        ],
        "weather": [
            label_encoders["weather"].transform([pred_weather])[0]
        ],
        "road_condition": [
            label_encoders["road_condition"].transform([pred_road])[0]
        ],
        "casualties": [pred_casualties],
        "hour": [pred_hour]
    })

    prediction = model.predict(input_data)[0]

    severity_label = label_encoders["severity"].inverse_transform(
        [prediction]
    )[0]

    if severity_label == "High":
        st.error(f"⚠️ Predicted Severity: {severity_label}")

    elif severity_label == "Medium":
        st.warning(f"⚠️ Predicted Severity: {severity_label}")

    else:
        st.success(f"✅ Predicted Severity: {severity_label}")



st.markdown("---")

st.markdown("""
<div style='text-align:center;color:gray'>
Developed by Sanjula Bandara | Data Science Undergraduate  | Sri Lanka 2026
</div>
""", unsafe_allow_html=True)