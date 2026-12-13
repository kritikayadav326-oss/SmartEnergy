import streamlit as st
import pandas as pd
import random
import math
from datetime import datetime, date, timedelta

# =========================================================
# SMART ENERGY ANALYZER
# Software simulation prototype | IoT-ready architecture
# =========================================================

st.set_page_config(
    page_title="Smart Energy Analyzer",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------- THEME -------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: linear-gradient(135deg,#07111f 0%,#0b1b2b 55%,#102536 100%); color:#eaf4fb; }
[data-testid="stSidebar"] { background:#091725; border-right:1px solid #20394d; }
[data-testid="stMetric"] { background:linear-gradient(145deg,#142d42,#102438); border:1px solid #29475d; padding:17px; border-radius:15px; }
[data-testid="stMetricValue"] { color:#4ce0ca; font-weight:800; }
[data-testid="stMetricLabel"] { color:#a9c1d2; }
h1,h2,h3 { color:#eff8ff; }
.stButton>button, .stDownloadButton>button { background:linear-gradient(90deg,#087f8c,#13b8a6); color:white; border:0; border-radius:10px; font-weight:700; min-height:2.6rem; }
.stButton>button:hover, .stDownloadButton>button:hover { background:#26d9c3; color:#071923; }
div[data-testid="stProgressBar"]>div>div { background:#25d5b8; }
hr { border-color:#29475d; }
.block-card { background:linear-gradient(145deg,#142d42,#102438); border:1px solid #29475d; border-radius:15px; padding:18px; margin-bottom:12px; }
.muted { color:#9db5c7; font-size:0.9rem; }
.pill { color:#4ce0ca; font-weight:800; letter-spacing:.08em; font-size:.78rem; }
div[data-testid="stDataFrame"] { border:1px solid #29475d; border-radius:12px; }
</style>
""", unsafe_allow_html=True)

# ---------------------- SESSION STATE --------------------
DEFAULT_APPLIANCES = [
    {"name":"Ceiling Fan","category":"Cooling","room":"Bedroom","power":75,"hours":8.0,"days":30,"on":True,"schedule":True},
    {"name":"LED Light","category":"Lighting","room":"Living Room","power":15,"hours":6.0,"days":30,"on":True,"schedule":True},
    {"name":"Television","category":"Entertainment","room":"Living Room","power":100,"hours":4.0,"days":30,"on":False,"schedule":True},
    {"name":"Air Conditioner","category":"Cooling","room":"Bedroom","power":1500,"hours":5.0,"days":30,"on":False,"schedule":True},
    {"name":"Refrigerator","category":"Kitchen","room":"Kitchen","power":180,"hours":10.0,"days":30,"on":True,"schedule":True},
    {"name":"Washing Machine","category":"Home Appliance","room":"Utility","power":500,"hours":1.0,"days":12,"on":False,"schedule":True},
    {"name":"Water Pump","category":"Motor","room":"Utility","power":750,"hours":1.0,"days":20,"on":False,"schedule":True},
]
if "appliances" not in st.session_state:
    st.session_state.appliances = [x.copy() for x in DEFAULT_APPLIANCES]
if "rate" not in st.session_state: st.session_state.rate = 8.0
if "load_limit" not in st.session_state: st.session_state.load_limit = 3000
if "voltage" not in st.session_state: st.session_state.voltage = 230.0
if "current" not in st.session_state: st.session_state.current = 2.5
if "frequency" not in st.session_state: st.session_state.frequency = 50.0
if "pf" not in st.session_state: st.session_state.pf = 0.90
if "temperature" not in st.session_state: st.session_state.temperature = 35
if "battery" not in st.session_state: st.session_state.battery = 85
if "history_seed" not in st.session_state: st.session_state.history_seed = 17

# ------------------------- HELPERS ------------------------
def monthly_kwh(item):
    return item["power"] * item["hours"] * item["days"] / 1000

def money(value):
    return f"₹{value:,.2f}"

def appliance_frame(items):
    if not items:
        return pd.DataFrame(columns=["name","category","room","power","hours","days","on","schedule"])
    frame = pd.DataFrame(items).copy()
    frame["Monthly Energy (kWh)"] = frame.apply(monthly_kwh, axis=1)
    frame["Estimated Cost (₹)"] = frame["Monthly Energy (kWh)"] * st.session_state.rate
    frame["Status"] = frame["on"].map({True:"ON", False:"OFF"})
    return frame

appliances = st.session_state.appliances
df_all = appliance_frame(appliances)
total_energy = float(df_all["Monthly Energy (kWh)"].sum()) if len(df_all) else 0.0
total_bill = total_energy * st.session_state.rate
active_items = [a for a in appliances if a["on"]]
active_count = len(active_items)
live_load = sum(a["power"] for a in active_items)
active_energy = sum(monthly_kwh(a) for a in active_items)

# -------------------------- SIDEBAR -----------------------
st.sidebar.markdown("# ⚡ Smart Energy Analyzer")
st.sidebar.caption("ENERGY INTELLIGENCE • SOFTWARE PROTOTYPE")
st.sidebar.markdown("---")
page = st.sidebar.radio("NAVIGATION", [
    "Overview Dashboard", "Appliance & Room Control", "Smart Gadgets Lab",
    "Energy Analytics", "AI Energy Advisor", "Bill & Savings Calculator",
    "Load Management", "Power Quality Lab", "Reports & Export", "About Project"
])