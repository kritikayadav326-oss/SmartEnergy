import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import random
import math
from datetime import datetime, date, timedelta

# ============================================================
# SMART ENERGY ANALYZER
# Software simulation prototype | IoT-ready architecture
# ============================================================

st.set_page_config(
    page_title="Smart Energy Analyzer",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------- DESIGN SYSTEM ---------------------------
BG = "#07111F"
PANEL = "#0D1B2A"
PANEL_2 = "#102438"
BORDER = "rgba(148, 190, 210, 0.14)"
TEAL = "#35D6C2"
CYAN = "#55B8F2"
TEXT = "#EAF4FA"
MUTED = "#91A8B9"
GREEN = "#39D98A"
AMBER = "#FFBE5C"
RED = "#FF6B78"

st.markdown(""" 
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root { color-scheme: dark; }
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp {
    background:
      radial-gradient(ellipse at 75% 0%, rgba(21,105,128,.16), transparent 34%),
      linear-gradient(135deg, #07111F 0%, #091827 52%, #0A1C2B 100%);
    color: #EAF4FA;
}
[data-testid="stHeader"] { background: rgba(7,17,31,.78); }
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#081522 0%,#0B1B2A 100%);
    border-right: 1px solid rgba(148,190,210,.13);
}
[data-testid="stSidebar"] > div { padding-top: 1.4rem; }
.block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1500px; }
h1,h2,h3,h4 { color:#F2F8FC !important; letter-spacing:-.035em; }
h1 { font-size:2.25rem !important; font-weight:800 !important; }
h2 { font-size:1.35rem !important; font-weight:700 !important; }
h3 { font-size:1.05rem !important; font-weight:700 !important; }
p, label, span { }
small, .muted { color:#91A8B9 !important; }
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(18,43,62,.96), rgba(12,30,46,.96));
    border:1px solid rgba(105,165,190,.19);
    border-radius:16px; padding:18px 19px;
    box-shadow:0 10px 30px rgba(0,0,0,.12);
}
div[data-testid="stMetricLabel"] { color:#9DB5C5 !important; font-size:.78rem; font-weight:700; }
div[data-testid="stMetricValue"] { color:#F3FAFD !important; font-size:1.7rem; font-weight:800; }
div[data-testid="stMetricDelta"] { font-size:.78rem; }
.stButton > button, .stDownloadButton > button, button[kind="primary"] {
    background:linear-gradient(100deg,#087F8C,#17B9A8) !important;
    color:#F5FFFF !important; border:0 !important; border-radius:10px !important;
    font-weight:700 !important; min-height:2.65rem;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background:linear-gradient(100deg,#12A9B4,#38DCC5) !important;
    transform:translateY(-1px); transition:.18s ease;
}
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
    background:#102438 !important; border-color:rgba(125,170,195,.25) !important;
    border-radius:9px !important;
}
input, textarea { color:#EAF4FA !important; }
[data-testid="stDataFrame"] { border:1px solid rgba(125,170,195,.2); border-radius:12px; }
[data-testid="stExpander"] { border:1px solid rgba(125,170,195,.18); border-radius:12px; background:rgba(13,27,42,.45); }
hr { border-color:rgba(148,190,210,.14) !important; }
.stProgress > div > div > div > div { background:linear-gradient(90deg,#0FA7B5,#42E0C5); }
div[role="radiogroup"] label { background:transparent; border-radius:9px; padding:7px 10px; }
div[role="radiogroup"] label:hover { background:rgba(53,214,194,.08); }
/* FIX TEXT VISIBILITY IN ALL ALERT BOXES */
div[data-testid="stAlert"] {
    border-radius: 12px !important;
    color: #244C38 !important;
    background: #F5F0E6 !important;
    border: 1px solid #A8BDA5 !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div {
    color: #244C38 !important;
}

/* SUCCESS BOX */
div[data-testid="stAlert"][kind="success"] {
    background: #E5F0E5 !important;
}

/* WARNING BOX */
div[data-testid="stAlert"][kind="warning"] {
    background: #F8EBDD !important;
}

/* ERROR BOX */
div[data-testid="stAlert"][kind="error"] {
    background: #F6E4E0 !important;
}

/* INFO BOX */
div[data-testid="stAlert"][kind="info"] {
    background: #E8EFE8 !important;
}
.eyebrow { color:#45D9C7; font-size:.72rem; font-weight:800; letter-spacing:.16em; text-transform:uppercase; }
.hero {
    background:linear-gradient(115deg,rgba(17,58,76,.92),rgba(13,35,53,.96));
    border:1px solid rgba(74,194,190,.25); border-radius:20px;
    padding:23px 25px; margin:8px 0 20px 0;
    box-shadow:0 16px 42px rgba(0,0,0,.16);
}
.hero-title { font-size:1.35rem; font-weight:750; color:#F3FBFF; margin:7px 0 5px; }
.hero-copy { color:#A9C0CF; font-size:.9rem; line-height:1.6; }
.status-dot { display:inline-block; width:8px; height:8px; border-radius:50%; background:#39D98A; margin-right:7px; box-shadow:0 0 12px #39D98A; }
.section-head { display:flex; justify-content:space-between; align-items:center; margin:22px 0 12px; }
.section-note { color:#8FA8BA; font-size:.78rem; }
.device-card {
    background:linear-gradient(145deg,rgba(17,42,60,.95),rgba(11,28,43,.95));
    border:1px solid rgba(125,170,195,.16); border-radius:14px;
    padding:15px; margin-bottom:10px;
}
.device-name { font-weight:700; color:#EAF4FA; }
.device-meta { color:#91A8B9; font-size:.78rem; margin-top:4px; }
.tag { display:inline-block; border-radius:30px; padding:4px 9px; font-size:.68rem; font-weight:800; letter-spacing:.06em; }
.tag-on { color:#52E3A0; background:rgba(57,217,138,.12); }
.tag-off { color:#A5B4C0; background:rgba(145,168,185,.12); }
div[data-testid="stPlotlyChart"] { border:1px solid rgba(125,170,195,.12); border-radius:14px; padding:5px; background:rgba(10,25,39,.42); }

</style>
""", unsafe_allow_html=True)

# --------------------------- SESSION STATE ---------------------------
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
for key, value in {
    "rate":8.0, "load_limit":3000, "voltage":230.0, "current":2.5,
    "frequency":50.0, "pf":0.90, "temperature":35, "battery":85,
    "history_seed":17
}.items():
    if key not in st.session_state:
        st.session_state[key] = value

# --------------------------- HELPERS ---------------------------
def monthly_kwh(item):
    return item["power"] * item["hours"] * item["days"] / 1000

def money(value):
    return f"₹{value:,.2f}"

def appliance_frame(items):
    cols = ["name","category","room","power","hours","days","on","schedule"]
    if not items:
        return pd.DataFrame(columns=cols + ["Monthly Energy (kWh)","Estimated Cost (₹)","Status"])
    frame = pd.DataFrame(items).copy()
    frame["Monthly Energy (kWh)"] = frame.apply(monthly_kwh, axis=1)
    frame["Estimated Cost (₹)"] = frame["Monthly Energy (kWh)"] * st.session_state.rate
    frame["Status"] = frame["on"].map({True:"ON",False:"OFF"})
    return frame

def chart_layout(fig, height=320):
    fig.update_layout(
        height=height, paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)", font=dict(color="#B8CBD7", family="Inter"),
        margin=dict(l=18,r=18,t=25,b=18),
        legend=dict(bgcolor="rgba(0,0,0,0)", orientation="h", y=1.12),
        xaxis=dict(showgrid=False, zeroline=False, linecolor="rgba(145,168,185,.18)"),
        yaxis=dict(showgrid=True, gridcolor="rgba(145,168,185,.12)", zeroline=False)
    )
    return fig

def header(title, subtitle, eyebrow="ENERGY INTELLIGENCE"):
    st.markdown(f"<div class='eyebrow'>{eyebrow}</div>", unsafe_allow_html=True)
    st.title(title)
    st.markdown(f"<div class='muted'>{subtitle}</div>", unsafe_allow_html=True)
    st.markdown("<hr>", unsafe_allow_html=True)

appliances = st.session_state.appliances
df_all = appliance_frame(appliances)
total_energy = float(df_all["Monthly Energy (kWh)"].sum()) if len(df_all) else 0.0
total_bill = total_energy * st.session_state.rate
active_items = [a for a in appliances if a["on"]]
active_count = len(active_items)
live_load = sum(a["power"] for a in active_items)
active_energy = sum(monthly_kwh(a) for a in active_items)

# --------------------------- SIDEBAR ---------------------------
with st.sidebar:
    st.markdown("<div style='font-size:1.35rem;font-weight:800;color:#F2FAFF'>⚡ Smart Energy</div>", unsafe_allow_html=True)
    st.markdown("<div class='eyebrow' style='margin-top:4px'>ANALYZER / CONTROL PLATFORM</div>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("<div class='eyebrow'>WORKSPACE</div>", unsafe_allow_html=True)
    page = st.radio("Navigate", [
        "Command Center", "Appliance Control", "Virtual IoT Lab",
        "Energy Analytics", "AI Energy Advisor", "Energy & Savings",
        "Load Management", "Power Quality Lab", "Reports Center", "About Project"
    ], label_visibility="collapsed")
    st.markdown("---")
    st.markdown("<div class='eyebrow'>SYSTEM CONFIGURATION</div>", unsafe_allow_html=True)
    st.session_state.rate = st.number_input("Electricity tariff (₹ / kWh)", 0.0, 100.0, float(st.session_state.rate), 0.5)
    st.session_state.load_limit = st.number_input("Maximum load limit (W)", 100, 50000, int(st.session_state.load_limit), 100)
    st.markdown("---")
    st.markdown("<span class='status-dot'></span><b style='color:#C9F7E8'>Simulation active</b>", unsafe_allow_html=True)
    st.caption("Software prototype · No physical meter connected")
    st.caption(f"Updated {datetime.now().strftime('%d %b %Y · %I:%M %p')}")

# --------------------------- COMMAND CENTER ---------------------------
if page == "Command Center":
    header("Energy Command Center", "A live-style operational overview of your simulated energy ecosystem.", "OVERVIEW / SYSTEM STATUS")
    st.markdown(f"""
    <div class="hero">
      <div class="eyebrow"><span class="status-dot"></span> SYSTEM OPERATIONAL · SIMULATION MODE</div>
      <div class="hero-title">Your energy system at a glance</div>
      <div class="hero-copy">Monitor connected appliances, review consumption patterns and identify opportunities to improve energy efficiency. All readings shown here are simulated or calculated from your inputs.</div>
    </div>""", unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("MONTHLY ENERGY", f"{total_energy:,.1f} kWh", "Calculated estimate")
    c2.metric("ESTIMATED MONTHLY BILL", money(total_bill), f"Tariff ₹{st.session_state.rate:.2f}/kWh")
    c3.metric("ACTIVE APPLIANCES", f"{active_count} / {len(appliances)}", "Software switch status")
    c4.metric("CURRENT CONNECTED LOAD", f"{live_load:,} W", f"Limit {st.session_state.load_limit:,} W")

    left,right = st.columns([1.55,1])
    with left:
        st.markdown("### Consumption profile")
        if len(df_all):
            chart = px.bar(df_all.sort_values("Monthly Energy (kWh)",ascending=True),
                x="Monthly Energy (kWh)", y="name", orientation="h",
                color="Monthly Energy (kWh)", color_continuous_scale=["#14536A","#27C8B7"],
                labels={"name":"Appliance","Monthly Energy (kWh)":"Monthly energy (kWh)"})
            chart.update_layout(coloraxis_showscale=False)
            st.plotly_chart(chart_layout(chart,350), use_container_width=True)
        else:
            st.info("Add appliances to see the consumption profile.")
    with right:
        st.markdown("### Device operations")
        for a in appliances:
            status_class = "tag-on" if a["on"] else "tag-off"
            status = "ONLINE" if a["on"] else "STANDBY"
            st.markdown(f"""<div class="device-card">
              <div style="display:flex;justify-content:space-between;gap:8px">
                <span class="device-name">{a['name']}</span>
                <span class="tag {status_class}">{status}</span>
              </div><div class="device-meta">{a['room']} · {a['power']} W rated</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("### Electrical system snapshot")
    p1,p2,p3,p4 = st.columns(4)
    p1.metric("Voltage",f"{st.session_state.voltage:.1f} V")
    p2.metric("Current",f"{st.session_state.current:.2f} A")
    p3.metric("Frequency",f"{st.session_state.frequency:.2f} Hz")
    p4.metric("Power factor",f"{st.session_state.pf:.2f}")
    st.caption("Illustrative/manual simulation values, not live instrument readings.")

    load_pct = live_load / st.session_state.load_limit if st.session_state.load_limit else 0
    st.markdown("### Load capacity")
    st.progress(min(load_pct,1.0), text=f"{load_pct*100:.1f}% of configured load limit")
    if load_pct > 1: st.error("Simulated load exceeds the configured limit.")
    elif load_pct >= .8: st.warning("Load is approaching the configured limit.")
    else: st.success("Simulated load is within the configured limit.")

# --------------------------- APPLIANCE CONTROL ---------------------------
elif page == "Appliance Control":
    header("Appliance & Room Control", "Manage device profiles, operating status and estimated energy use.", "DEVICE MANAGEMENT")
    with st.expander("＋ Register a new appliance", expanded=True):
        with st.form("add_device_form", clear_on_submit=True):
            a,b,c = st.columns(3)
            name = a.text_input("Device name")
            category = b.selectbox("Category",["Cooling","Lighting","Kitchen","Entertainment","Motor","Home Appliance","Other"])
            room = c.selectbox("Room / Location",["Bedroom","Living Room","Kitchen","Bathroom","Office","Utility","Other"])
            d,e,f = st.columns(3)
            power = d.number_input("Rated power (W)",1,20000,100,10)
            hours = e.number_input("Usage per day (hours)",0.0,24.0,2.0,0.5)
            days = f.number_input("Usage days per month",1,31,30)
            submitted = st.form_submit_button("＋ Add appliance")
            if submitted:
                if name.strip():
                    st.session_state.appliances.append({"name":name.strip(),"category":category,"room":room,"power":int(power),"hours":float(hours),"days":int(days),"on":False,"schedule":True})
                    st.success(f"{name.strip()} added.")
                    st.rerun()
                else: st.warning("Enter a device name.")
    st.markdown("### Registered devices")
    for idx,item in enumerate(st.session_state.appliances):
        with st.container(border=True):
            x1,x2,x3,x4,x5 = st.columns([2.2,1,1,1.2,0.8])
            x1.markdown(f"**{item['name']}**")
            x1.caption(f"{item['category']} · {item['room']} · {item['power']} W")
            x2.metric("Monthly units",f"{monthly_kwh(item):.1f} kWh")
            state = x3.toggle("Power",value=item["on"],key=f"device_toggle_{idx}")
            st.session_state.appliances[idx]["on"] = state
            st.session_state.appliances[idx]["schedule"] = x4.checkbox("Schedule",value=item.get("schedule",True),key=f"sched_{idx}")
            if x5.button("Remove",key=f"remove_{idx}"):
                st.session_state.appliances.pop(idx)
                st.rerun()
            with st.expander("Edit usage profile"):
                e1,e2,e3 = st.columns(3)
                st.session_state.appliances[idx]["power"] = e1.number_input("Power (W)",1,20000,int(item["power"]),key=f"edit_power_{idx}")
                st.session_state.appliances[idx]["hours"] = e2.number_input("Hours/day",0.0,24.0,float(item["hours"]),0.5,key=f"edit_hours_{idx}")
                st.session_state.appliances[idx]["days"] = e3.number_input("Days/month",1,31,int(item["days"]),key=f"edit_days_{idx}")

# --------------------------- VIRTUAL IOT LAB ---------------------------
elif page == "Virtual IoT Lab":
    header("Virtual IoT Laboratory", "Explore software representations of smart meters, sensors, motors and connected devices.", "IOT / DEVICE SIMULATION")
    st.warning("Simulation only: these controls do not communicate with or operate physical hardware.")
    gadget_data = [
        ("01","Digital energy meter","Voltage, current, real power and estimated energy."),
        ("02","Temperature sensor","Equipment temperature and threshold monitoring."),
        ("03","Battery monitor","Battery state-of-charge simulation."),
        ("04","Smart lighting node","Software-controlled lighting load."),
        ("05","Motor monitor","Motor operating state and rated load."),
        ("06","Smart plug","Appliance ON/OFF state through this application."),
        ("07","IoT gateway","Future ESP32 / Wi-Fi / MQTT integration point."),
        ("08","Current sensor","Manual current input for electrical calculations.")
    ]
    cols = st.columns(4)
    for i,(num,title,desc) in enumerate(gadget_data):
        with cols[i%4]:
            st.markdown(f"""<div class="device-card" style="min-height:145px">
              <div class="eyebrow">VIRTUAL NODE {num}</div><div class="device-name" style="margin:10px 0 6px">{title}</div>
              <div class="device-meta">{desc}</div><div class="tag tag-on" style="margin-top:13px">SIMULATED</div>
            </div>""",unsafe_allow_html=True)
    st.markdown("### Sensor input panel")
    s1,s2,s3 = st.columns(3)
    with s1: st.session_state.temperature = st.slider("Equipment temperature (°C)",0,120,int(st.session_state.temperature))
    with s2: st.session_state.battery = st.slider("Battery charge (%)",0,100,int(st.session_state.battery))
    with s3:
        st.metric("Sensor network", "8 virtual nodes")
        st.metric("Gateway status", "Simulation active")
    q1,q2 = st.columns(2)
    q1.metric("Temperature reading",f"{st.session_state.temperature} °C")
    q2.metric("Battery state of charge",f"{st.session_state.battery}%")
    st.progress(st.session_state.battery/100)
    if st.session_state.temperature >= 80: st.error("Critical temperature warning in the simulation.")
    elif st.session_state.temperature >= 65: st.warning("Temperature is elevated in the simulation.")
    else: st.success("Temperature is within the demonstration range.")
    if st.session_state.battery <= 20: st.warning("Battery level is low in the simulation.")

# --------------------------- ENERGY ANALYTICS ---------------------------
elif page == "Energy Analytics":
    header("Energy Analytics", "Explore consumption distribution, estimated costs and illustrative usage trends.", "DATA / PERFORMANCE")
    if not len(df_all):
        st.info("Add appliances to generate analytics.")
    else:
        k1,k2,k3 = st.columns(3)
        k1.metric("Estimated energy",f"{total_energy:.2f} kWh")
        k2.metric("Energy of switched-on devices",f"{active_energy:.2f} kWh")
        k3.metric("Estimated monthly cost",money(total_bill))
        l,r = st.columns(2)
        with l:
            fig = px.pie(df_all,names="name",values="Monthly Energy (kWh)",hole=.66,
                         color_discrete_sequence=["#35D6C2","#55B8F2","#7B8CFF","#FFBE5C","#F47C9B","#9BDFC9"])
            fig.update_traces(textposition="outside",textinfo="percent")
            st.markdown("### Energy share by appliance")
            st.plotly_chart(chart_layout(fig,350),use_container_width=True)
        with r:
            cat = df_all.groupby("category",as_index=False)["Monthly Energy (kWh)"].sum()
            fig = px.bar(cat,x="category",y="Monthly Energy (kWh)",color="category",
                         color_discrete_sequence=["#35D6C2","#55B8F2","#7B8CFF","#FFBE5C"])
            fig.update_layout(showlegend=False)
            st.markdown("### Consumption by category")
            st.plotly_chart(chart_layout(fig,350),use_container_width=True)
        st.markdown("### 30-day illustrative consumption trend")
        rng = random.Random(st.session_state.history_seed)
        avg = total_energy/30 if total_energy else 0
        trend = pd.DataFrame([{"Date":date.today()-timedelta(days=29-i),"Energy (kWh)":max(0,avg*rng.uniform(.72,1.28))} for i in range(30)])
        fig = px.area(trend,x="Date",y="Energy (kWh)",color_discrete_sequence=[TEAL])
        fig.update_traces(line=dict(width=2),fillcolor="rgba(53,214,194,.13)")
        st.plotly_chart(chart_layout(fig,330),use_container_width=True)
        st.caption("The 30-day trend is generated sample data based on appliance estimates; it is not recorded meter history.")
        with st.expander("View detailed appliance dataset"):
            st.dataframe(df_all,use_container_width=True)

# --------------------------- AI ENERGY ADVISOR ---------------------------
elif page == "AI Energy Advisor":
    header("AI Energy Advisor", "Understand unusual usage patterns and receive explainable energy-saving suggestions.", "INTELLIGENCE / RECOMMENDATIONS")
    st.info("Current intelligence engine: transparent rule-based analysis. A trained ML model will be added in a later development stage.")
    findings = []
    for a in appliances:
        e = monthly_kwh(a)
        if a["hours"] >= 18: findings.append(("High daily runtime",a["name"],f"Configured usage is {a['hours']} hours/day. Verify whether this estimate is accurate."))
        if a["power"] >= 1500: findings.append(("High rated power",a["name"],f"Rated power is {a['power']} W. Review peak-load timing and usage."))
        if e >= 100: findings.append(("High monthly energy",a["name"],f"Estimated use is {e:.1f} kWh/month. Review settings and operating habits."))
        if a["on"] and a["hours"] <= 0: findings.append(("Usage profile check",a["name"],"Device is ON but configured usage is zero hours/day."))
    if findings:
        st.markdown("### Findings")
        for kind,name,detail in findings:
            st.warning(f"**{kind} · {name}** — {detail}")
    else:
        st.success("No unusual patterns were flagged by the current rule set.")
    score = 95 if total_energy<=100 else 85 if total_energy<=250 else 75 if total_energy<=400 else 60 if total_energy<=600 else 45
    a,b = st.columns([1,2])
    with a:
        st.metric("Illustrative efficiency score",f"{score}/100")
        st.progress(score/100)
    with b:
        st.markdown("### Recommended actions")
        suggestions = []
        if any(a["category"]=="Cooling" and a["hours"]>6 for a in appliances): suggestions.append("Review cooling schedules and avoid unnecessary operating hours.")
        if any(a["category"]=="Lighting" and a["power"]>20 for a in appliances): suggestions.append("Consider efficient LED lighting where suitable.")
        if live_load > st.session_state.load_limit: suggestions.append("Reduce simultaneous operation of high-load appliances.")
        suggestions += ["Switch off devices when they are not required.","Compare estimated usage with actual electricity bills.","Check appliance ratings and usage assumptions periodically."]
        for item in suggestions: st.write("• "+item)
    st.caption("The score is a prototype indicator, not an audited efficiency rating.")

# --------------------------- ENERGY & SAVINGS ---------------------------
elif page == "Energy & Savings":
    header("Energy & Savings Optimizer", "Test how practical changes in usage could affect electricity costs and emissions.", "COST / SUSTAINABILITY")
    a,b = st.columns(2)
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
    st.markdown("### Carbon impact estimate")
    carbon_factor = st.number_input("Grid emission factor (kg CO₂/kWh)",0.0,2.0,0.716,0.01)
    st.metric("Potential CO₂ reduction",f"{saved_units*carbon_factor:.2f} kg")
    st.caption("Simplified estimates only. Actual tariffs may include slabs, fixed charges, taxes and adjustments.")

# --------------------------- LOAD MANAGEMENT ---------------------------
elif page == "Load Management":
    header("Load Management", "Inspect connected load and identify possible overload conditions in the simulation.", "OPERATIONS / LOAD BALANCING")
    a,b = st.columns(2)
    a.metric("Configured maximum load",f"{st.session_state.load_limit:,} W")
    b.metric("Current simulated ON load",f"{live_load:,} W")
    load_pct = live_load/st.session_state.load_limit if st.session_state.load_limit else 0
    st.progress(min(load_pct,1.0),text=f"{load_pct*100:.1f}% of configured limit")
    if live_load > st.session_state.load_limit: st.error("OVERLOAD: simulated ON load is above the configured limit.")
    elif load_pct >= .8: st.warning("High loading: simulated load has reached at least 80% of the configured limit.")
    else: st.success("Simulated load is below the warning threshold.")
    active_df = df_all[df_all["on"]][["name","room","power"]] if len(df_all) else pd.DataFrame()
    if len(active_df):
        fig = px.bar(active_df.sort_values("power"),x="power",y="name",orientation="h",color="power",
                     color_continuous_scale=["#14536A","#35D6C2"],labels={"power":"Rated load (W)","name":"Device"})
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(chart_layout(fig,330),use_container_width=True)
    else: st.info("No appliances are currently switched ON.")
    st.caption("Planning simulation only. It does not trip breakers, shed loads or switch physical devices.")

# --------------------------- POWER QUALITY LAB ---------------------------
elif page == "Power Quality Lab":
    header("Power Quality Laboratory", "Explore single-phase electrical parameters using editable input values.", "ELECTRICAL ENGINEERING / E&TC")
    l,r = st.columns(2)
    with l:
        st.session_state.voltage = st.number_input("Voltage (V)",0.0,500.0,float(st.session_state.voltage),1.0)
        st.session_state.current = st.number_input("Current (A)",0.0,100.0,float(st.session_state.current),0.1)
    with r:
        st.session_state.frequency = st.number_input("Frequency (Hz)",0.0,100.0,float(st.session_state.frequency),0.1)
        st.session_state.pf = st.slider("Power factor",0.0,1.0,float(st.session_state.pf),0.01)
    apparent = st.session_state.voltage*st.session_state.current
    real = apparent*st.session_state.pf
    reactive = math.sqrt(max(0,apparent**2-real**2))
    p1,p2,p3 = st.columns(3)
    p1.metric("Apparent power",f"{apparent:.2f} VA")
    p2.metric("Real power",f"{real:.2f} W")
    p3.metric("Reactive power",f"{reactive:.2f} VAR")
    gauge = go.Figure(go.Indicator(mode="gauge+number",value=st.session_state.pf,
        title={"text":"Power factor"},gauge={"axis":{"range":[0,1]},"bar":{"color":TEAL},
        "bgcolor":"rgba(0,0,0,0)","bordercolor":"rgba(145,168,185,.2)",
        "steps":[{"range":[0,.7],"color":"#392B38"},{"range":[.7,.9],"color":"#344052"},{"range":[.9,1],"color":"#174A4A"}]}))
    st.plotly_chart(chart_layout(gauge,260),use_container_width=True)
    if st.session_state.voltage < 207 or st.session_state.voltage > 253: st.warning("Voltage is outside the illustrative 230 V ±10% range.")
    else: st.success("Voltage is within the illustrative range.")
    if st.session_state.frequency < 49.5 or st.session_state.frequency > 50.5: st.warning("Frequency is outside the illustrative 50 Hz ±0.5 Hz range.")
    else: st.success("Frequency is within the illustrative range.")
    st.caption("Assumptions: single-phase S=VI, P=VI×PF and Q=√(S²−P²). Not live instrument readings.")

# --------------------------- REPORTS CENTER ---------------------------
elif page == "Reports Center":
    header("Reports & Export Center", "Export your current appliance model and energy estimates for documentation.", "DATA / EXPORT")
    if len(df_all):
        report = df_all[["name","category","room","power","hours","days","Status","Monthly Energy (kWh)","Estimated Cost (₹)"]].copy()
        st.dataframe(report,use_container_width=True,hide_index=True)
        csv = report.to_csv(index=False).encode("utf-8")
        summary = pd.DataFrame([{"Generated at":datetime.now().isoformat(timespec="seconds"),"Devices":len(appliances),"Active devices":active_count,"Estimated monthly energy (kWh)":total_energy,"Tariff (₹/kWh)":st.session_state.rate,"Estimated bill (₹)":total_bill,"Simulated active load (W)":live_load}])
        x,y = st.columns(2)
        x.download_button("Download appliance report · CSV",csv,"smart_energy_report.csv","text/csv",use_container_width=True)
        y.download_button("Download system summary · CSV",summary.to_csv(index=False).encode("utf-8"),"smart_energy_summary.csv","text/csv",use_container_width=True)
    else: st.info("There is no data to export yet.")
    st.caption("PDF report generation will be added in a later milestone.")

# --------------------------- ABOUT PROJECT ---------------------------
elif page == "About Project":
    header("About Smart Energy Analyzer", "Project scope, engineering concepts and future hardware integration.", "PROJECT / DOCUMENTATION")
    st.markdown("""<div class="hero"><div class="eyebrow">E&TC · ENERGY MONITORING · IOT-READY</div>
    <div class="hero-title">An intelligent energy monitoring and optimization platform</div>
    <div class="hero-copy">A software-first prototype for estimating appliance energy consumption, visualising usage, exploring electrical parameters and identifying potential energy-saving opportunities.</div></div>""",unsafe_allow_html=True)
    st.markdown("### Technology foundation")
    tech = pd.DataFrame([
        ["Python","Application logic and engineering calculations"],
        ["Streamlit","Interactive web application"],
        ["Pandas / NumPy","Data handling and numerical processing"],
        ["Plotly","Interactive data visualisation"],
        ["Scikit-learn","Planned anomaly detection and machine learning"],
        ["SQLite","Planned persistent local storage"]
    ],columns=["Technology","Purpose"])
    st.dataframe(tech,use_container_width=True,hide_index=True)
    st.markdown("### Future hardware architecture")
    st.code("Energy meter / sensors  →  ESP32  →  Wi-Fi / MQTT  →  Backend API  →  Smart Energy Analyzer",language="text")
    st.warning("Physical mains wiring, relay switching and meter installation require correctly rated equipment and qualified supervision. This software prototype is not a safety or protection device.")
    st.markdown("### Current prototype limitations")
    st.write("- Appliance readings and sensor values are simulated or manually entered.")
    st.write("- The AI advisor currently uses explainable rules, not a trained model.")
    st.write("- Bill and carbon calculations are estimates, not official utility calculations.")

st.markdown("<hr>",unsafe_allow_html=True)
st.markdown("<div style='display:flex;justify-content:space-between;flex-wrap:wrap;color:#718A9C;font-size:.74rem'><span>SMART ENERGY ANALYZER · SOFTWARE PROTOTYPE</span><span>Designed for energy visibility and engineering exploration</span></div>",unsafe_allow_html=True)
