import streamlit as st
import pandas as pd
import random
import math
import sqlite3
from pathlib import Path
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
@import url('https://fonts.googleapis.com/css2?family=Bodoni+Moda:opsz,wght@6..96,500;6..96,600;6..96,700&family=Instrument+Serif:ital@0;1&display=swap');

:root {
    --forest: #228B52;
    --deep-forest: #174A35;
    --cream: #F5F0E6;
    --soft-cream: #FFFDF6;
    --green-text: #193D2B;
    --coral: #A84336;
    --sage: #D5DFD2;
}

html, body, [class*="css"], [data-testid="stAppViewContainer"] {
    font-family: 'Instrument Serif', serif;
}
.stApp, [data-testid="stAppViewContainer"] {
    background: var(--cream) !important;
    color: var(--green-text) !important;
}
.main .block-container { padding-top: 2rem; }

h1, h2, h3, h4, h5, h6,
[data-testid="stHeading"] h1, [data-testid="stHeading"] h2,
[data-testid="stHeading"] h3 {
    font-family: 'Bodoni Moda', serif !important;
    color: var(--deep-forest) !important;
    font-weight: 700 !important;
    letter-spacing: -0.35px;
}
p, label, span, div, li, .stMarkdown, .stCaption {
    color: inherit;
}

/* Left navigation: keep Streamlit's native collapse/expand controls visible. */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, var(--deep-forest), #216744) !important;
    border-right: 1px solid var(--sage);
}
[data-testid="stSidebar"] * { color: var(--cream) !important; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3 {
    font-family: 'Bodoni Moda', serif !important;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: rgba(245,240,230,0.10);
    border: 1px solid rgba(245,240,230,0.18);
    border-radius: 9px;
    padding: 7px 10px;
    margin: 3px 0;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(245,240,230,0.20);
}

/* Cards, metrics and custom content boxes */
[data-testid="stMetric"], .block-card,
div[data-testid="stExpander"], div[data-testid="stDataFrame"],
div[data-testid="stTable"] {
    background: var(--soft-cream) !important;
    color: var(--green-text) !important;
    border: 1px solid var(--sage) !important;
    border-radius: 14px !important;
}
[data-testid="stMetric"] { padding: 17px; }
[data-testid="stMetricLabel"], [data-testid="stMetricDelta"] {
    color: var(--deep-forest) !important;
}
[data-testid="stMetricValue"] {
    color: var(--forest) !important;
    font-weight: 700 !important;
}
.block-card { padding: 18px; margin-bottom: 12px; }
.muted { color: #526B5B !important; font-size: 1rem; }
.pill { color: var(--forest) !important; font-weight: 700; letter-spacing: .08em; font-size: .78rem; }

/* Inputs and selection widgets */
.stTextInput input, .stNumberInput input, .stTextArea textarea,
.stDateInput input, .stTimeInput input,
[data-baseweb="select"] > div, [data-baseweb="input"] > div {
    background: var(--soft-cream) !important;
    color: var(--green-text) !important;
    border-color: var(--sage) !important;
    border-radius: 9px !important;
}
input, textarea { color: var(--green-text) !important; }
[data-baseweb="select"] *, [data-baseweb="popover"] *,
[data-baseweb="menu"] * { color: var(--green-text) !important; }
.stSlider [data-testid="stTickBar"] { color: var(--green-text) !important; }

/* Green buttons with cream text; coral hover */
.stButton > button, .stDownloadButton > button,
[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(90deg, var(--forest) 50%, var(--cream) 50%) !important;
    background-size: 200% 100% !important;
    background-position: left center !important;
    color: var(--cream) !important;
    border: 1px solid var(--forest) !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    min-height: 2.6rem;
    transition: all .2s ease;
}
.stButton > button *, .stDownloadButton > button *,
[data-testid="stFormSubmitButton"] > button * { color: var(--cream) !important; }
.stButton > button:hover, .stDownloadButton > button:hover,
[data-testid="stFormSubmitButton"] > button:hover {
    background: var(--coral) !important;
    background-image: none !important;
    border-color: var(--coral) !important;
    color: var(--cream) !important;
}

/* Alerts and notice boxes: change text only; preserve their existing backgrounds */
[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] * {
    color: var(--cream) !important;
}

/* Tables, charts, separators and progress */
[data-testid="stDataFrame"] *, [data-testid="stTable"] * {
    color: var(--green-text) !important;
}
div[data-testid="stProgressBar"] > div > div { background: var(--forest) !important; }
hr { border-color: var(--sage) !important; }
[data-testid="stExpander"] summary { color: var(--deep-forest) !important; }
[data-testid="stExpander"] [data-testid="stMarkdownContainer"] { color: var(--green-text) !important; }
[data-testid="stCaptionContainer"] { color: #526B5B !important; }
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
# ---------------------- SQLITE DATABASE -------------------
# The database is stored beside this Python file and survives app restarts.
DB_PATH = Path(__file__).resolve().parent / "smart_energy.db"
DEFAULT_SETTINGS = {
    "rate": 8.0, "load_limit": 3000, "voltage": 230.0,
    "current": 2.5, "frequency": 50.0, "pf": 0.90,
    "temperature": 35, "battery": 85, "history_seed": 17
}

def get_db_connection():
    return sqlite3.connect(DB_PATH, timeout=10)

def initialize_database():
    with get_db_connection() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS appliances (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL, category TEXT NOT NULL, room TEXT NOT NULL,
            power INTEGER NOT NULL, hours REAL NOT NULL, days INTEGER NOT NULL,
            is_on INTEGER NOT NULL, schedule INTEGER NOT NULL
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS settings (
            setting_key TEXT PRIMARY KEY, setting_value TEXT NOT NULL
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS energy_history (
            recorded_date TEXT PRIMARY KEY,
            recorded_at TEXT NOT NULL,
            total_energy_kwh REAL NOT NULL,
            estimated_cost REAL NOT NULL,
            active_devices INTEGER NOT NULL,
            total_load_w INTEGER NOT NULL
        )""")
def load_database_state():
    with get_db_connection() as conn:
        rows = conn.execute("SELECT name, category, room, power, hours, days, is_on, schedule FROM appliances ORDER BY id").fetchall()
        saved_settings = dict(conn.execute("SELECT setting_key, setting_value FROM settings").fetchall())
    if rows:
        st.session_state.appliances = [
            {"name": r[0], "category": r[1], "room": r[2], "power": int(r[3]),
             "hours": float(r[4]), "days": int(r[5]), "on": bool(r[6]), "schedule": bool(r[7])}
            for r in rows
        ]
    else:
        st.session_state.appliances = [x.copy() for x in DEFAULT_APPLIANCES]
    for key, default in DEFAULT_SETTINGS.items():
        try:
            st.session_state[key] = type(default)(saved_settings[key]) if key in saved_settings else default
        except (TypeError, ValueError):
            st.session_state[key] = default

def save_database_state():
    with get_db_connection() as conn:
        conn.execute("DELETE FROM appliances")
        conn.executemany(
            "INSERT INTO appliances (name, category, room, power, hours, days, is_on, schedule) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            [(a["name"], a["category"], a["room"], int(a["power"]), float(a["hours"]),
              int(a["days"]), int(bool(a["on"])), int(bool(a.get("schedule", True))))
             for a in st.session_state.appliances]
        )
        conn.executemany(
            "INSERT OR REPLACE INTO settings (setting_key, setting_value) VALUES (?, ?)",
            [(key, str(st.session_state[key])) for key in DEFAULT_SETTINGS]
        )

initialize_database()
if "database_loaded" not in st.session_state:
    load_database_state()
    st.session_state.database_loaded = True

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
st.sidebar.markdown("---")
st.sidebar.markdown("### ⚙️ Electricity Settings")
st.session_state.rate = st.sidebar.number_input("Electricity tariff (₹ / kWh)", min_value=0.0, max_value=100.0, value=float(st.session_state.rate), step=0.5)
st.session_state.load_limit = st.sidebar.number_input("Maximum load limit (W)", min_value=100, max_value=50000, value=int(st.session_state.load_limit), step=100)
st.sidebar.markdown("---")
st.sidebar.markdown("🟢 **Simulation running**")
st.sidebar.caption("No physical meter or IoT device is connected.")
st.sidebar.success("SQLite database connected")
st.sidebar.caption("Appliances and settings are saved locally.")
st.sidebar.caption(f"Updated: {datetime.now().strftime('%d %b %Y, %I:%M %p')}")

# --------------------------- HEADER -----------------------
def header(title, subtitle):
    st.title(title)
    st.markdown(f"<div class='muted'>{subtitle}</div>", unsafe_allow_html=True)
    st.markdown("---")

# ===================== 1. DASHBOARD =======================
if page == "Overview Dashboard":
    header("⚡ Energy Command Center", "A unified view of household electricity usage, estimated cost and device activity.")
    st.markdown(f"""<div class="block-card"><span class="pill">● SYSTEM ONLINE — SIMULATION MODE</span>
    <span style="float:right;color:#9db5c7">{datetime.now().strftime('%d %b %Y | %H:%M:%S')}</span>
    <h3>Welcome to your energy control room</h3><span class="muted">Monitor simulated appliance data, explore trends and identify energy-saving opportunities.</span></div>""", unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("EST. MONTHLY ENERGY", f"{total_energy:,.1f} kWh")
    c2.metric("EST. MONTHLY BILL", money(total_bill))
    c3.metric("DEVICES SWITCHED ON", f"{active_count}/{len(appliances)}")
    c4.metric("CURRENT SIMULATED LOAD", f"{live_load:,} W")

    left,right = st.columns([1.45,1])
    with left:
        st.subheader("Monthly energy by appliance")
        if len(df_all):
            chart_df = df_all.set_index("name")[["Monthly Energy (kWh)"]]
            st.bar_chart(chart_df)
        else: st.info("Add appliances to see the chart.")
    with right:
        st.subheader("Device status")
        for a in appliances:
            st.write(f"{'🟢' if a['on'] else '⚪'} **{a['name']}** · {a['room']} · {'ON' if a['on'] else 'OFF'}")
    st.markdown("---")
    st.subheader("Electrical snapshot")
    p1,p2,p3,p4 = st.columns(4)
    p1.metric("Voltage",f"{st.session_state.voltage:.1f} V")
    p2.metric("Current",f"{st.session_state.current:.2f} A")
    p3.metric("Frequency",f"{st.session_state.frequency:.2f} Hz")
    p4.metric("Power factor",f"{st.session_state.pf:.2f}")
    st.caption("Electrical values are illustrative/manual simulation values, not live measurements.")

# ================== 2. APPLIANCE CONTROL =================
elif page == "Appliance & Room Control":
    header("🔌 Appliance & Room Control", "Add devices, edit their usage assumptions, and switch simulated devices ON or OFF.")
    with st.expander("＋ Add a new appliance", expanded=True):
        with st.form("add_device_form", clear_on_submit=True):
            a,b,c = st.columns(3)
            name = a.text_input("Device name",key="new_device_name")
            category = b.selectbox("Category",["Cooling","Lighting","Kitchen","Entertainment","Motor","Home Appliance","Other"])
            room = c.selectbox("Room / Location",["Bedroom","Living Room","Kitchen","Bathroom","Office","Utility","Other"])
            d,e,f = st.columns(3)
            power = d.number_input("Rated power (W)",min_value=1,max_value=20000,value=100,step=10)
            hours = e.number_input("Usage per day (hours)",min_value=0.0,max_value=24.0,value=2.0,step=0.5)
            days = f.number_input("Usage days per month",min_value=1,max_value=31,value=30)
            submitted = st.form_submit_button("Add appliance")
            if submitted:
                if name.strip():
                    st.session_state.appliances.append({"name":name.strip(),"category":category,"room":room,"power":int(power),"hours":float(hours),"days":int(days),"on":False,"schedule":True})
                    st.success(f"{name.strip()} added.")
                    st.rerun()
                else: st.warning("Please enter a device name.")

    st.subheader("Your devices")
    if not st.session_state.appliances: st.info("No devices yet. Add one above.")
    for idx, item in enumerate(st.session_state.appliances):
        with st.container(border=True):
            x1,x2,x3,x4,x5 = st.columns([2.1,1,1,1,1])
            x1.markdown(f"**{item['name']}**")
            x1.caption(f"{item['category']} · {item['room']} · {item['power']} W")
            x2.metric("Monthly kWh",f"{monthly_kwh(item):.1f}")
            state = x3.toggle("Power",value=item["on"],key=f"device_toggle_{idx}")
            st.session_state.appliances[idx]["on"] = state
            st.session_state.appliances[idx]["schedule"] = x4.checkbox("Schedule enabled",value=item.get("schedule",True),key=f"sched_{idx}")
            if x5.button("Remove",key=f"remove_{idx}"):
                st.session_state.appliances.pop(idx)
                st.rerun()
            with st.expander("Edit device usage"):
                e1,e2,e3 = st.columns(3)
                st.session_state.appliances[idx]["power"] = e1.number_input("Power (W)",1,20000,int(item["power"]),key=f"edit_power_{idx}")
                st.session_state.appliances[idx]["hours"] = e2.number_input("Hours/day",0.0,24.0,float(item["hours"]),0.5,key=f"edit_hours_{idx}")
                st.session_state.appliances[idx]["days"] = e3.number_input("Days/month",1,31,int(item["days"]),key=f"edit_days_{idx}")

    st.markdown("---")
    st.subheader("Room-wise estimated energy")
    room_df = df_all.groupby("room",as_index=False)["Monthly Energy (kWh)"].sum() if len(df_all) else pd.DataFrame()
    if len(room_df): st.bar_chart(room_df.set_index("room"))

# ======================== 3. GADGETS ======================
elif page == "Smart Gadgets Lab":
    header("📡 Smart Gadgets Lab", "A virtual IoT laboratory for experimenting with meters, sensors, smart plugs and motor loads.")
    st.warning("All devices and sensor readings on this page are simulated in software. They do not control real appliances.")
    gadget_data = [
        ("⚡","Digital Energy Meter","Illustrative voltage, current, power and energy values."),
        ("🌡️","Temperature Sensor","Simulated equipment temperature and warning threshold."),
        ("🔋","Battery Monitor","Simulated battery state of charge."),
        ("💡","Smart Lighting","Lighting load represented by an appliance entry."),
        ("🌀","Motor Monitor","Motor load status and estimated energy."),
        ("🔌","Smart Plug","Software ON/OFF control through Appliance & Room Control."),
        ("📶","IoT Gateway","Future communication bridge for ESP32 / Wi-Fi integration."),
        ("🧭","Current Sensor","Illustrative current input for electrical calculations."),
    ]
    cols = st.columns(4)
    for i,(icon,title,desc) in enumerate(gadget_data):
        with cols[i%4]:
            st.markdown(f"<div class='block-card'><h2>{icon}</h2><b>{title}</b><br><span class='muted'>{desc}</span><br><br><span class='pill'>SIMULATED</span></div>",unsafe_allow_html=True)
    st.subheader("Sensor simulator")
    s1,s2 = st.columns(2)
    with s1:
        st.session_state.temperature = st.slider("Equipment temperature (°C)",0,120,int(st.session_state.temperature))
        st.session_state.battery = st.slider("Battery charge (%)",0,100,int(st.session_state.battery))
    with s2:
        st.metric("Temperature reading",f"{st.session_state.temperature} °C")
        st.metric("Battery state of charge",f"{st.session_state.battery}%")
        st.progress(st.session_state.battery/100)
    if st.session_state.temperature >= 80: st.error("Critical temperature warning: inspect the simulated equipment.")
    elif st.session_state.temperature >= 65: st.warning("Temperature is elevated in this simulation.")
    else: st.success("Temperature is within the configured demonstration range.")
    if st.session_state.battery <= 20: st.warning("Low battery level in the simulation.")

# ======================== 4. ANALYTICS ====================
elif page == "Energy Analytics":
    header("📊 Energy Analytics", "Compare appliances, categories and rooms using calculated monthly consumption.")
    if not len(df_all): st.info("Add appliances to generate analytics.")
    else:
        active_df = df_all[df_all["on"]].copy()
        k1,k2,k3 = st.columns(3)
        k1.metric("All-device estimated energy",f"{total_energy:.2f} kWh")
        k2.metric("Switched-on device energy",f"{active_energy:.2f} kWh")
        k3.metric("Estimated total cost",money(total_bill))
        left,right = st.columns(2)
        with left:
            st.subheader("Consumption by appliance")
            st.bar_chart(df_all.set_index("name")["Monthly Energy (kWh)"])
        with right:
            st.subheader("Estimated cost by appliance")
            st.bar_chart(df_all.set_index("name")["Estimated Cost (₹)"])
        cat = df_all.groupby("category")["Monthly Energy (kWh)"].sum().sort_values(ascending=False)
        room = df_all.groupby("room")["Monthly Energy (kWh)"].sum().sort_values(ascending=False)
        l,r = st.columns(2)
        with l:
            st.subheader("Energy by category")
            st.bar_chart(cat)
        with r:
            st.subheader("Energy by room")
            st.bar_chart(room)
        st.subheader("Illustrative 30-day usage trend")
        daily = []
        rng = random.Random(st.session_state.history_seed)
        avg = total_energy/30 if total_energy else 0
        for day in range(30):
            daily.append({"Day":date.today()-timedelta(days=29-day),"Estimated Energy (kWh)":max(0,avg*rng.uniform(0.72,1.28))})
        trend = pd.DataFrame(daily).set_index("Day")
        st.line_chart(trend)
        st.caption("The 30-day trend is generated sample data based on your appliance estimates; it is not historical meter data.")
        with st.expander("View detailed data table"):
            st.dataframe(df_all,use_container_width=True)

# ======================== 5. AI ADVISOR ===================
elif page == "AI Energy Advisor":
    header("🧠 AI Energy Advisor", "Explainable rule-based checks that highlight possible energy-saving opportunities.")
    st.info("This prototype uses transparent rules, not a trained machine-learning model or cloud AI service.")
    if not appliances: st.info("Add appliances to receive insights.")
    else:
        findings = []
        for a in appliances:
            e = monthly_kwh(a)
            if a["hours"] >= 18:
                findings.append(("High daily runtime",a["name"],f"Configured usage is {a['hours']} hours/day. Check whether the runtime estimate is accurate."))
            if a["power"] >= 1500:
                findings.append(("High rated power",a["name"],f"Rated power is {a['power']} W. High-power devices can strongly affect peak load."))
            if e >= 100:
                findings.append(("High monthly energy",a["name"],f"Estimated use is {e:.1f} kWh/month. Review hours, settings and operating habits."))
            if a["on"] and a["hours"] <= 0:
                findings.append(("Usage assumption check",a["name"],"Device is marked ON but configured usage is zero hours/day."))
        if findings:
            for kind,name,detail in findings:
                st.warning(f"**{kind} — {name}:** {detail}")
        else: st.success("No unusual pattern was flagged by the current simple rules.")
        st.subheader("Energy efficiency indicator")
        if total_energy <= 100: score = 95
        elif total_energy <= 250: score = 85
        elif total_energy <= 400: score = 75
        elif total_energy <= 600: score = 60
        else: score = 45
        st.metric("Illustrative efficiency score",f"{score}/100")
        st.progress(score/100)
        st.caption("This score is a simple prototype indicator based on total estimated monthly energy. It is not an audited efficiency rating.")
        st.subheader("Suggested actions")
        suggestions = []
        if any(a["category"]=="Cooling" and a["hours"]>6 for a in appliances):
            suggestions.append("Review cooling schedules and set practical temperature targets.")
        if any(a["category"]=="Lighting" and a["power"]>20 for a in appliances):
            suggestions.append("Consider efficient LED lighting where appropriate.")
        if live_load > st.session_state.load_limit:
            suggestions.append("The simulated active load exceeds your configured load limit. Review simultaneous device operation.")
        suggestions += ["Switch off devices when they are not required.","Check appliance power ratings and actual usage hours periodically.","Compare estimated bills with your electricity bill to improve input accuracy."]
        for s in suggestions: st.write("• "+s)

# ======================== 6. BILL & SAVINGS ===============
elif page == "Bill & Savings Calculator":
    header("💡 Bill & Savings Calculator", "Estimate electricity charges and test how usage changes could affect your monthly cost.")
    a,b,c = st.columns(3)
    a.metric("Estimated monthly units",f"{total_energy:.2f} kWh")
    b.metric("Estimated monthly bill",money(total_bill))
    reduction = st.slider("Simulate reduction in energy use (%)",0,80,15)
    saved_units = total_energy*reduction/100
    new_units = total_energy-saved_units
    new_bill = new_units*st.session_state.rate
    saved_money = total_bill-new_bill
    x,y,z = st.columns(3)
    x.metric("New estimated units",f"{new_units:.2f} kWh")
    y.metric("New estimated bill",money(new_bill))
    z.metric("Potential monthly saving",money(saved_money),delta=f"{reduction}% usage reduction")
    st.progress(reduction/100)
    st.subheader("Estimated carbon impact")
    carbon_factor = st.number_input("Illustrative grid emission factor (kg CO₂/kWh)",min_value=0.0,max_value=2.0,value=0.716,step=0.01)
    st.metric("Potential CO₂ reduction",f"{saved_units*carbon_factor:.2f} kg")
    st.caption("This is a simplified estimate. Actual electricity tariffs may include slabs, fixed charges, taxes and other adjustments. The carbon factor is editable and illustrative.")

# ======================== 7. LOAD MANAGEMENT =============
elif page == "Load Management":
    header("⚖️ Load Management", "Inspect simulated connected load and identify potential overload conditions.")
    st.metric("Configured maximum load",f"{st.session_state.load_limit:,} W")
    st.metric("Current simulated ON load",f"{live_load:,} W")
    load_pct = live_load/st.session_state.load_limit if st.session_state.load_limit else 0
    st.progress(min(load_pct,1.0))
    if live_load > st.session_state.load_limit:
        st.error("OVERLOAD CONDITION: simulated ON load is above the configured limit.")
    elif load_pct >= 0.8:
        st.warning("High loading: simulated load has reached at least 80% of the configured limit.")
    else: st.success("Simulated load is below the warning threshold.")
    st.subheader("Active load contributors")
    active_load_df = df_all[df_all["on"]][["name","room","power"]].sort_values("power",ascending=False) if len(df_all) else pd.DataFrame()
    if len(active_load_df): st.bar_chart(active_load_df.set_index("name")["power"])
    else: st.info("No appliances are currently switched ON.")
    st.caption("This is a planning simulation only. It does not trip breakers, shed loads or switch physical devices.")

# ======================== 8. POWER QUALITY ================
elif page == "Power Quality Lab":
    header("⚙️ Power Quality Lab", "Explore basic single-phase electrical calculations using manually entered values.")
    l,r = st.columns(2)
    with l:
        st.session_state.voltage = st.number_input("Voltage (V)",min_value=0.0,max_value=500.0,value=float(st.session_state.voltage),step=1.0)
        st.session_state.current = st.number_input("Current (A)",min_value=0.0,max_value=100.0,value=float(st.session_state.current),step=0.1)
    with r:
        st.session_state.frequency = st.number_input("Frequency (Hz)",min_value=0.0,max_value=100.0,value=float(st.session_state.frequency),step=0.1)
        st.session_state.pf = st.slider("Power factor",0.0,1.0,float(st.session_state.pf),0.01)
    apparent = st.session_state.voltage*st.session_state.current
    real = apparent*st.session_state.pf
    reactive = math.sqrt(max(0,apparent**2-real**2))
    p1,p2,p3 = st.columns(3)
    p1.metric("Apparent power",f"{apparent:.2f} VA")
    p2.metric("Real power",f"{real:.2f} W")
    p3.metric("Reactive power",f"{reactive:.2f} VAR")
    if st.session_state.voltage < 207 or st.session_state.voltage > 253: st.warning("Voltage is outside the illustrative 230 V ±10% range.")
    else: st.success("Voltage is within the illustrative range.")
    if st.session_state.frequency < 49.5 or st.session_state.frequency > 50.5: st.warning("Frequency is outside the illustrative 50 Hz ±0.5 Hz range.")
    else: st.success("Frequency is within the illustrative range.")
    st.caption("Simplified calculations assume a single-phase system and use S=VI, P=VI×PF and Q=√(S²−P²). Values are not live instrument readings.")

# ======================== 9. REPORTS ======================
elif page == "Reports & Export":
    header("📁 Reports & Export", "Download your current simulated appliance data for documentation and further analysis.")
    st.subheader("Appliance energy report")
    if len(df_all):
        report = df_all[["name","category","room","power","hours","days","Status","Monthly Energy (kWh)","Estimated Cost (₹)"]].copy()
        st.dataframe(report,use_container_width=True)
        csv = report.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Download appliance report (CSV)",data=csv,file_name="smart_energy_report.csv",mime="text/csv")
        summary = pd.DataFrame([{"Generated at":datetime.now().isoformat(timespec="seconds"),"Devices":len(appliances),"Active devices":active_count,"Estimated monthly energy (kWh)":total_energy,"Tariff (₹/kWh)":st.session_state.rate,"Estimated bill (₹)":total_bill,"Simulated active load (W)":live_load}])
        st.download_button("⬇️ Download summary (CSV)",data=summary.to_csv(index=False).encode("utf-8"),file_name="smart_energy_summary.csv",mime="text/csv")
    else: st.info("There is no data to export yet.")

# ======================== 10. ABOUT ======================
elif page == "About Project":
    header("🖥️ About Smart Energy Analyzer", "Project overview, engineering concepts and possible hardware integration.")
    st.markdown("""
    <div class="block-card"><span class="pill">E&TC • ENERGY MONITORING • IOT-READY</span>
    <h3>Project objective</h3>
    <span class="muted">Smart Energy Analyzer is a software-first prototype for estimating appliance energy consumption, visualising usage, exploring electrical parameters and identifying possible savings.</span></div>
    """,unsafe_allow_html=True)
    st.subheader("Current technology")
    st.write("- Python — application logic and calculations")
    st.write("- Streamlit — interactive web application")
    st.write("- Pandas — tabular data handling")
    st.write("- Streamlit charts — visual analytics")
    st.write("- SQLite — local storage for appliances and application settings")
    st.success("Database persistence is enabled: your appliance list and settings are saved on this computer.")
    st.caption(f"Local database file: {DB_PATH.name}")
    st.subheader("Possible future hardware architecture")
    st.code("Energy Meter / Sensors  →  ESP32  →  Wi-Fi / MQTT  →  Backend API  →  Smart Energy Analyzer",language="text")
    st.write("Potential hardware: ESP32, PZEM-004T energy meter, current/voltage sensors, temperature sensor and appropriately rated isolated relay modules.")
    st.warning("Physical mains wiring, relay switching and meter installation require correctly rated equipment and qualified supervision. This software prototype must not be treated as a safety or protection device.")
    st.subheader("Important limitations")
    st.write("- All appliance readings and sensor values are simulated or manually entered.")
    st.write("- The AI advisor is rule-based and explainable, not a trained AI model.")
    st.write("- Bill and carbon calculations are estimates, not official utility calculations.")
    st.caption("Smart Energy Analyzer | Educational E&TC portfolio prototype")

# Save the latest appliance and settings state after every completed app run.
save_database_state()

st.sidebar.markdown("---")
st.sidebar.caption("Smart Energy Analyzer • SQLite-enabled prototype")
