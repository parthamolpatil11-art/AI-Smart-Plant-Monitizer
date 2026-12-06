
import streamlit as st
import pandas as pd
from datetime import datetime

# ============================================================
# AI SMART PLANT DOCTOR
# Futuristic Dark Green Dashboard
# ============================================================

st.set_page_config(
    page_title="AI Smart Plant Doctor",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- SAMPLE DATA ----------------------------
# These are demonstration values, NOT live sensor readings.

PLANTS = {
    "Tulsi": {
        "moisture": 42,
        "temperature": 28.0,
        "humidity": 65,
        "type": "Herb",
        "description": "Aromatic medicinal plant"
    },
    "Mint": {
        "moisture": 48,
        "temperature": 28.0,
        "humidity": 65,
        "type": "Herb",
        "description": "Fresh aromatic herb"
    },
    "Money Plant": {
        "moisture": 50,
        "temperature": 28.0,
        "humidity": 65,
        "type": "Indoor foliage",
        "description": "Popular indoor ornamental plant"
    },
    "Lychee": {
        "moisture": 46,
        "temperature": 28.0,
        "humidity": 65,
        "type": "Fruit plant",
        "description": "Tropical fruit plant"
    },
    "Carambola": {
        "moisture": 44,
        "temperature": 28.0,
        "humidity": 65,
        "type": "Fruit plant",
        "description": "Star fruit plant"
    }
}

PLANT_NAMES = list(PLANTS.keys())
NAVIGATION = [
    "Overview",
    "Plant Health",
    "Analytics",
    "AI Doctor",
    "Sensor Control"
]

# -------------------- SESSION STATE --------------------------

if "active_section" not in st.session_state:
    st.session_state.active_section = "Overview"

if "side_nav" not in st.session_state:
    st.session_state.side_nav = "Overview"

if "top_nav" not in st.session_state:
    st.session_state.top_nav = "Overview"

if "selected_plant" not in st.session_state:
    st.session_state.selected_plant = "Tulsi"


def change_from_sidebar():
    selected = st.session_state.side_nav
    st.session_state.active_section = selected
    st.session_state.top_nav = selected


def change_from_top():
    selected = st.session_state.top_nav
    st.session_state.active_section = selected
    st.session_state.side_nav = selected


# -------------------- CUSTOM CSS ----------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(
            circle at 10% 5%,
            rgba(16, 185, 129, 0.12),
            transparent 28%
        ),
        linear-gradient(135deg, #07130f 0%, #0b1d16 55%, #07130f 100%);
    color: #e5f5eb;
}

/* Hide Streamlit decoration */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header[data-testid="stHeader"] {
    background: transparent;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0b2118, #07140f);
    border-right: 1px solid rgba(52, 211, 153, 0.18);
}

/* Text */
h1, h2, h3, h4 {
    color: #e5f5eb !important;
}

p, label, span {
    color: #c4d9cc;
}

/* Main title */
.hero-title {
    font-size: 36px;
    font-weight: 850;
    letter-spacing: -1px;
    color: #ecfdf5;
    margin-bottom: 4px;
}

.hero-subtitle {
    color: #8fb6a0;
    font-size: 14px;
    margin-bottom: 22px;
}

/* Status badge */
.status-pill {
    display: inline-block;
    padding: 7px 13px;
    border-radius: 30px;
    background: rgba(16, 185, 129, 0.12);
    border: 1px solid rgba(52, 211, 153, 0.35);
    color: #6ee7b7;
    font-size: 12px;
    font-weight: 700;
}

/* Metric cards */
.metric-card {
    background: linear-gradient(
        145deg,
        rgba(18, 48, 35, 0.96),
        rgba(10, 30, 22, 0.96)
    );
    border: 1px solid rgba(52, 211, 153, 0.18);
    border-radius: 18px;
    padding: 20px;
    min-height: 135px;
    transition: all 0.25s ease;
    box-shadow: 0 8px 25px rgba(0,0,0,0.12);
}

.metric-card:hover {
    transform: translateY(-6px);
    border-color: #34d399;
    box-shadow: 0 12px 32px rgba(16,185,129,0.16);
}

.metric-label {
    color: #8fb6a0;
    font-size: 13px;
}

.metric-value {
    color: #ecfdf5;
    font-size: 30px;
    font-weight: 800;
    margin-top: 8px;
}

.metric-note {
    color: #6ee7b7;
    font-size: 12px;
    margin-top: 5px;
}

/* Plant cards */
.plant-card {
    background: linear-gradient(
        145deg,
        #102b20,
        #0b1c14
    );
    border: 1px solid rgba(52, 211, 153, 0.20);
    border-radius: 17px;
    padding: 18px;
    margin-bottom: 12px;
    transition: all 0.25s ease;
}

.plant-card:hover {
    transform: translateY(-5px) scale(1.01);
    border-color: #34d399;
    box-shadow: 0 10px 28px rgba(16,185,129,0.15);
}

.plant-name {
    color: #ecfdf5;
    font-size: 18px;
    font-weight: 750;
}

.plant-type {
    color: #8fb6a0;
    font-size: 12px;
}

.plant-reading {
    color: #6ee7b7;
    font-size: 25px;
    font-weight: 800;
    margin-top: 13px;
}

/* Section headings */
.section-heading {
    color: #d1fae5;
    font-size: 23px;
    font-weight: 750;
    margin-top: 15px;
    margin-bottom: 14px;
}

/* Info panel */
.info-panel {
    background: rgba(16, 45, 32, 0.78);
    border: 1px solid rgba(52, 211, 153, 0.2);
    border-radius: 16px;
    padding: 18px;
}

/* Navigation radio buttons */
div[role="radiogroup"] {
    gap: 8px;
}

div[role="radiogroup"] label {
    background: rgba(16, 45, 32, 0.72);
    border: 1px solid rgba(52, 211, 153, 0.18);
    border-radius: 12px;
    padding: 9px 14px;
    transition: all 0.2s ease;
}

div[role="radiogroup"] label:hover {
    background: rgba(16, 185, 129, 0.2);
    border-color: #34d399;
    transform: translateY(-2px);
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #059669, #10b981);
    color: white;
    border: 0;
    border-radius: 11px;
    padding: 10px 18px;
    font-weight: 700;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #10b981, #34d399);
    color: #052e1b;
    transform: translateY(-2px);
    box-shadow: 0 7px 20px rgba(16,185,129,0.25);
}

/* Select boxes */
div[data-baseweb="select"] > div {
    background-color: #102b20;
    border-color: rgba(52, 211, 153, 0.3);
    border-radius: 10px;
}

/* Progress bars */
div[data-testid="stProgressBar"] > div {
    background-color: #173b2a;
}

div[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, #059669, #6ee7b7);
}

/* Dividers */
hr {
    border-color: rgba(52, 211, 153, 0.15);
}

/* Responsive title */
@media (max-width: 700px) {
    .hero-title {
        font-size: 27px;
    }
}

</style>
""", unsafe_allow_html=True)


# -------------------- REUSABLE FUNCTIONS ---------------------

def metric_card(label, value, note):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


def plant_card(name, data):
    st.markdown(f"""
    <div class="plant-card">
        <div class="plant-name">🌿 {name}</div>
        <div class="plant-type">{data['type']}</div>
        <div class="plant-reading">{data['moisture']}%</div>
        <div class="plant-type">Demo soil moisture reading</div>
    </div>
    """, unsafe_allow_html=True)


def heading(title, description=""):
    st.markdown(
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )
    if description:
        st.caption(description)


# -------------------- SIDEBAR -------------------------------

with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding:12px 0 18px;">
        <div style="font-size:42px;">🌿</div>
        <div style="font-size:20px; font-weight:850; color:#d1fae5;">
            PLANT DOCTOR
        </div>
        <div style="font-size:11px; color:#6ee7b7; letter-spacing:2px;">
            AI MONITORING SYSTEM
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### Navigation")

    st.radio(
        "Choose a section",
        NAVIGATION,
        key="side_nav",
        label_visibility="collapsed",
        on_change=change_from_sidebar
    )

    st.markdown("---")

    st.markdown("### System status")

    st.markdown("""
    <div class="info-panel">
        <div style="color:#fbbf24;font-weight:700;">
            ● DEMO MODE
        </div>
        <div style="color:#9ab9a7;font-size:12px;margin-top:6px;">
            ESP32 not connected
        </div>
        <div style="color:#9ab9a7;font-size:12px;">
            Simulated sensor values
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.caption("AI SMART PLANT DOCTOR")
    st.caption("Project dashboard • Version 2.0")


# -------------------- TOP HEADER ----------------------------

left, right = st.columns([3, 1])

with left:
    st.markdown(
        '<div class="hero-title">AI SMART PLANT DOCTOR</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="hero-subtitle">'
        'Intelligent plant monitoring and analytics control centre'
        '</div>',
        unsafe_allow_html=True
    )

with right:
    st.markdown(
        '<div style="text-align:right;padding-top:10px;">'
        '<span class="status-pill">● SIMULATION MODE</span>'
        '</div>',
        unsafe_allow_html=True
    )

st.markdown("---")

# -------------------- TOP NAVIGATION ------------------------

st.radio(
    "Dashboard sections",
    NAVIGATION,
    key="top_nav",
    horizontal=True,
    label_visibility="collapsed",
    on_change=change_from_top
)

section = st.session_state.active_section

st.markdown("---")


# ============================================================
# SECTION 1: OVERVIEW
# ============================================================

if section == "Overview":

    st.markdown("## System Overview")
    st.caption("A quick view of your five monitored plants.")

    col1, col2, col3 = st.columns(3)

    with col1:
        metric_card("TOTAL PLANTS", "05", "Separate plant pots")

    with col2:
        metric_card("AIR TEMPERATURE", "28.0 °C", "Simulated DHT11 reading")

    with col3:
        metric_card("AIR HUMIDITY", "65%", "Simulated DHT11 reading")

    st.markdown("")
    heading("Plant Monitoring Grid", "Illustrative soil moisture values")

    plant_columns = st.columns(3)

    for index, (name, data) in enumerate(PLANTS.items()):
        with plant_columns[index % 3]:
            plant_card(name, data)

    st.markdown("")
    heading("System Information")

    info1, info2 = st.columns(2)

    with info1:
        st.markdown("""
        <div class="info-panel">
            <h4>🟢 Dashboard</h4>
            <p>Online dashboard interface is running.</p>
            <p>Current mode: Simulation</p>
        </div>
        """, unsafe_allow_html=True)

    with info2:
        st.markdown("""
        <div class="info-panel">
            <h4>🔌 Hardware</h4>
            <p>ESP32 connection: Not connected</p>
            <p>Live sensor integration: Pending</p>
        </div>
        """, unsafe_allow_html=True)


# ============================================================
# SECTION 2: PLANT HEALTH
# ============================================================

elif section == "Plant Health":

    st.markdown("## Plant Health Centre")
    st.caption("Explore each plant separately.")

    selected = st.selectbox(
        "Select a plant",
        PLANT_NAMES,
        key="selected_plant"
    )

    data = PLANTS[selected]

    st.markdown(f"### 🌿 {selected}")

    st.write(data["description"])
    st.caption("Plant category: " + data["type"])

    a, b, c = st.columns(3)

    with a:
        metric_card(
            "SOIL MOISTURE",
            f"{data['moisture']}%",
            "Simulated reading"
        )

    with b:
        metric_card(
            "TEMPERATURE",
            f"{data['temperature']} °C",
            "Shared simulated air reading"
        )

    with c:
        metric_card(
            "AIR HUMIDITY",
            f"{data['humidity']}%",
            "Shared simulated air reading"
        )

    heading("Moisture Reading")

    st.progress(data["moisture"] / 100)

    st.info(
        "This percentage is illustrative demo data. "
        "Real sensor percentages require individual sensor calibration. "
        "No watering recommendation is being generated yet."
    )

    heading("All Plant Profiles")

    for name, plant in PLANTS.items():
        with st.expander(f"🌱 {name}"):
            st.write("Category:", plant["type"])
            st.write("Description:", plant["description"])
            st.write("Demo soil moisture:", str(plant["moisture"]) + "%")


# ============================================================
# SECTION 3: ANALYTICS
# ============================================================

elif section == "Analytics":

    st.markdown("## Plant Analytics Centre")
    st.caption("Charts below use demonstration data, not recorded history.")

    moisture_df = pd.DataFrame({
        "Plant": PLANT_NAMES,
        "Soil Moisture (%)": [
            PLANTS[name]["moisture"] for name in PLANT_NAMES
        ]
    }).set_index("Plant")

    heading("Soil Moisture Comparison")

    st.bar_chart(
        moisture_df,
        color="#10b981"
    )

    heading("Environmental Readings")

    environment_df = pd.DataFrame({
        "Temperature (°C)": [27, 27.5, 28, 28.5, 28],
        "Humidity (%)": [62, 64, 65, 66, 65]
    }, index=["Sample 1", "Sample 2", "Sample 3", "Sample 4", "Sample 5"])

    st.line_chart(
        environment_df,
        color=["#34d399", "#60a5fa"]
    )

    st.warning(
        "These chart points are sample values created for the dashboard. "
        "They are not historical sensor measurements."
    )


# ============================================================
# SECTION 4: AI DOCTOR
# ============================================================

elif section == "AI Doctor":

    st.markdown("## AI Plant Doctor")
    st.caption("Future plant leaf image analysis module.")

    st.markdown("""
    <div class="info-panel">
        <h3>🧠 AI LEAF ANALYSIS</h3>
        <p>
            This section will eventually use an image classification
            model to examine uploaded plant leaf photographs.
        </p>
        <p style="color:#6ee7b7;">
            AI MODEL STATUS: NOT INTEGRATED YET
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Upload a plant leaf image")

    uploaded_file = st.file_uploader(
        "Choose a JPG, JPEG or PNG image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:
        st.image(
            uploaded_file,
            caption="Uploaded leaf image",
            use_container_width=True
        )

        st.info(
            "Image preview is working. AI classification has not "
            "been connected yet, so no disease prediction is being made."
        )

    st.markdown("### Planned AI features")

    st.write("- Leaf image classification")
    st.write("- Defined plant categories")
    st.write("- Model confidence display")
    st.write("- Prediction history")
    st.write("- Explanation of model limitations")


# ============================================================
# SECTION 5: SENSOR CONTROL
# ============================================================

elif section == "Sensor Control":

    st.markdown("## Sensor Control Centre")
    st.caption("Hardware connection and monitoring information.")

    a, b = st.columns(2)

    with a:
        metric_card("ESP32", "OFFLINE", "Hardware not connected")

    with b:
        metric_card("SENSORS", "06", "5 moisture + 1 DHT11 planned")

    heading("Planned Sensor Setup")

    sensor_data = pd.DataFrame({
        "Sensor": [
            "Soil Sensor 1",
            "Soil Sensor 2",
            "Soil Sensor 3",
            "Soil Sensor 4",
            "Soil Sensor 5",
            "DHT11"
        ],
        "Assigned Plant / Purpose": [
            "Tulsi",
            "Mint",
            "Money Plant",
            "Lychee",
            "Carambola",
            "Shared air temperature and humidity"
        ],
        "Connection": ["Not connected"] * 6
    })

    st.dataframe(
        sensor_data,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Hardware integration status")

    st.warning(
        "The ESP32 and physical sensors have not been connected. "
        "The displayed values are simulated."
    )

    st.markdown("### Planned integration")

    st.write("1. Five capacitive soil moisture sensors.")
    st.write("2. One DHT11 temperature and humidity sensor.")
    st.write("3. One ESP32 microcontroller.")
    st.write("4. Python serial data processing.")
    st.write("5. Live Streamlit dashboard updates.")


# -------------------- FOOTER --------------------------------

st.markdown("---")

st.markdown("""
<div style="text-align:center;padding:12px;color:#729985;font-size:12px;">
    🌿 AI SMART PLANT DOCTOR
    <br>
    Built with Python • Streamlit • ESP32 (planned) • AI (planned)
    <br>
    Educational Science Exhibition Project
</div>
""", unsafe_allow_html=True)
