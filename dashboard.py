
import streamlit as st

# ----------------------------------
# 1. PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="AI Smart Plant Doctor",
    page_icon="🌱",
    layout="wide"
)

# ----------------------------------
# 2. DESIGN
# ----------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #F4F8F3;
}

.block-container {
    padding-top: 2rem;
}

.hero {
    background: linear-gradient(120deg, #123C2D, #286044);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 36px;
}

.hero p {
    color: #D5E9DC;
}

.sensor-card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #E1EAE0;
    box-shadow: 0 3px 12px rgba(30,70,40,0.06);
}

.sensor-label {
    color: #587263;
    font-size: 15px;
}

.sensor-value {
    color: #173F2E;
    font-size: 30px;
    font-weight: bold;
}

.section-title {
    color: #173F2E;
    font-size: 24px;
    font-weight: bold;
    margin-top: 25px;
    margin-bottom: 15px;
}

div[data-testid="stSidebar"] {
    background-color: #E8F1E8;
}
</style>
""", unsafe_allow_html=True)


# ----------------------------------
# 3. HEADER
# ----------------------------------

st.markdown("""
<div class="hero">
    <h1>🌱 AI Smart Plant Doctor</h1>
    <p>Five-Plant Intelligent Monitoring System</p>
    <b>SIMULATION MODE</b>
</div>
""", unsafe_allow_html=True)


# ----------------------------------
# 4. PLANT DATABASE
# ----------------------------------

plants = {
    "Tulsi": {
        "soil_moisture": 42
    },

    "Mint": {
        "soil_moisture": 48
    },

    "Money Plant": {
        "soil_moisture": 50
    },

    "Lychee": {
        "soil_moisture": 46
    },

    "Carambola": {
        "soil_moisture": 44
    }
}

# Shared air sensor readings
temperature = 28.0
humidity = 65.0


# ----------------------------------
# 5. SIDEBAR
# ----------------------------------

st.sidebar.title("🌿 Plant Controls")

plant_name = st.sidebar.selectbox(
    "Select a Plant",
    list(plants.keys())
)

st.sidebar.divider()

st.sidebar.info(
    "Five plants are configured. "
    "Each plant will have its own soil sensor."
)

st.sidebar.caption(
    "ESP32 connection: Not connected"
)


# ----------------------------------
# 6. SELECTED PLANT DATA
# ----------------------------------

plant = plants[plant_name]

moisture = plant["soil_moisture"]


# ----------------------------------
# 7. SENSOR READINGS
# ----------------------------------

st.markdown(
    '<div class="section-title">Environmental Readings</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
    <div class="sensor-card">
        <div class="sensor-label">🌡️ Air Temperature</div>
        <div class="sensor-value">{temperature} °C</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="sensor-card">
        <div class="sensor-label">💧 Air Humidity</div>
        <div class="sensor-value">{humidity} %</div>
    </div>
    """, unsafe_allow_html=True)


# ----------------------------------
# 8. SELECTED PLANT MOISTURE
# ----------------------------------

st.markdown(
    '<div class="section-title">Individual Plant Monitoring</div>',
    unsafe_allow_html=True
)

st.subheader(plant_name)

st.metric(
    label="Simulated Soil Moisture",
    value=f"{moisture}%"
)

st.progress(moisture)

st.caption(
    "Illustrative value only. Actual moisture percentages "
    "will require individual sensor calibration."
)


# ----------------------------------
# 9. ALL FIVE PLANTS
# ----------------------------------

st.markdown(
    '<div class="section-title">Five-Plant Overview</div>',
    unsafe_allow_html=True
)

for name, data in plants.items():

    st.write(f"**{name}**")

    st.progress(data["soil_moisture"])

    st.caption(
        f"Simulated reading: {data['soil_moisture']}%"
    )


# ----------------------------------
# 10. CONNECTION STATUS
# ----------------------------------

st.divider()

st.subheader("Hardware Connection")

st.warning(
    "ESP32 not connected. Dashboard is currently "
    "using simulated readings."
)

st.caption(
    "AI Smart Plant Doctor | Student Science Exhibition Project"
)
