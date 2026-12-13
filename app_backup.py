import streamlit as st
import pandas as pd
import random
from datetime import datetime

# =============== PAGE CONFIG ===============
st.set_page_config(
    page_title="SmartEnergy | Energy Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============== DESIGN ===============
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #07111f, #0b1928, #101d30);
    color: #e8f2ff;
}

[data-testid="stSidebar"] {
    background: #0a1726;
    border-right: 1px solid #1d354a;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #142b40, #102235);
    border: 1px solid #24445b;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 5px 20px #00000030;
}

[data-testid="stMetricValue"] {
    color: #42e6d0;
    font-weight: 800;
}

[data-testid="stMetricLabel"] {
    color: #a8c3d8;
}

h1, h2, h3 {
    color: #e9f7ff;
}

h1 {
    font-weight: 800;
}

.stButton > button {
    background: linear-gradient(90deg, #087f8c, #12b8a6);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #20d6c1;
    color: #061522;
}

div[data-testid="stProgressBar"] > div > div {
    background-color: #22d3b5;
}

hr {
    border-color: #24445b;
}

.card {
    background: linear-gradient(145deg, #142b40, #102235);
    border: 1px solid #24445b;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
}

.small-label {
    color: #8daabd;
    font-size: 13px;
}

.status {
    color: #42e6a4;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

# =============== SESSION DATA ===============
if "appliances" not in st.session_state:
    st.session_state.appliances = [
        {"name": "Ceiling Fan", "power": 75, "hours": 8, "days": 30, "room": "Bedroom", "on": True},
        {"name": "LED Light", "power": 15, "hours": 6, "days": 30, "room": "Living Room", "on": True},
        {"name": "Television", "power": 100, "hours": 4, "days": 30, "room": "Living Room", "on": True},
        {"name": "Air Conditioner", "power": 1500, "hours": 5, "days": 30, "room": "Bedroom", "on": False}
    ]

if "rate" not in st.session_state:
    st.session_state.rate = 8.0

if "voltage" not in st.session_state:
    st.session_state.voltage = 230.0

if "current" not in st.session_state:
    st.session_state.current = 2.5

if "frequency" not in st.session_state:
    st.session_state.frequency = 50.0

if "power_factor" not in st.session_state:
    st.session_state.power_factor = 0.90

# =============== CALCULATIONS ===============
appliances = st.session_state.appliances

def energy(a):
    return a["power"] * a["hours"] * a["days"] / 1000

total_energy = sum(energy(a) for a in appliances)
total_bill = total_energy * st.session_state.rate
total_power = sum(a["power"] for a in appliances if a["on"])
active_count = sum(1 for a in appliances if a["on"])

# =============== SIDEBAR ===============
st.sidebar.markdown("# ⚡ SmartEnergy")
st.sidebar.caption("ENERGY INTELLIGENCE PLATFORM")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "Appliance Control",
        "Smart Gadgets",
        "Energy Analytics",
        "AI Insights",
        "Savings Simulator",
        "Power Quality",
        "System Information"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### SYSTEM STATUS")
st.sidebar.markdown("🟢 Software Simulation Active")
st.sidebar.caption("IoT hardware: Future integration")

st.sidebar.markdown("---")
st.sidebar.markdown("### ELECTRICITY SETTINGS")

st.session_state.rate = st.sidebar.number_input(
    "Electricity rate (₹/unit)",
    min_value=0.0,
    value=float(st.session_state.rate),
    step=0.5
)

st.sidebar.caption("Prototype version | SmartEnergy")

# =============== HEADER ===============
def header(title, subtitle):
    st.markdown(f"# {title}")
    st.markdown(f"<p style='color:#8daabd'>{subtitle}</p>",
                unsafe_allow_html=True)
    st.markdown("---")

# =============== DASHBOARD ===============
if page == "Dashboard":

    header(
        "⚡ Energy Command Center",
        "Intelligent electricity monitoring and management dashboard"
    )

    st.markdown(
        f"<div class='card'>"
        f"<span class='status'>● SYSTEM ONLINE</span>"
        f"<span style='float:right;color:#8daabd'>"
        f"{datetime.now().strftime('%d %b %Y | %H:%M')}</span>"
        f"<br><br><b>Welcome to SmartEnergy</b><br>"
        f"<span class='small-label'>Your energy monitoring system is ready.</span>"
        f"</div>",
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("MONTHLY ENERGY", f"{total_energy:.2f} kWh")
    c2.metric("ESTIMATED BILL", f"₹{total_bill:.2f}")
    c3.metric("ACTIVE APPLIANCES", f"{active_count}")
    c4.metric("CONNECTED DEVICES", f"{len(appliances)}")

    st.markdown("### 📊 Energy Overview")

    if appliances:
        df = pd.DataFrame(appliances)
        df["Energy (kWh)"] = df.apply(energy, axis=1)

        left, right = st.columns([1.5, 1])

        with left:
            st.markdown("#### Appliance-wise Consumption")
            st.bar_chart(df.set_index("name")["Energy (kWh)"])

        with right:
            st.markdown("#### Device Status")
            for a in appliances:
                status = "🟢 ON" if a["on"] else "⚪ OFF"
                st.write(f"**{a['name']}** — {status}")

    st.markdown("---")
    st.markdown("### ⚙️ Electrical Parameters")

    p1, p2, p3, p4 = st.columns(4)
    p1.metric("Voltage", f"{st.session_state.voltage} V")
    p2.metric("Current", f"{st.session_state.current} A")
    p3.metric("Frequency", f"{st.session_state.frequency} Hz")
    p4.metric("Power Factor", f"{st.session_state.power_factor:.2f}")

    st.caption("Electrical parameter values are simulated, not live sensor readings.")

# =============== APPLIANCE CONTROL ===============
elif page == "Appliance Control":

    header("🔌 Appliance Control", "Manage your electrical appliances")

    st.markdown("### Add New Appliance")

    with st.form("add_appliance"):
        c1, c2 = st.columns(2)

        with c1:
            name = st.text_input("Appliance Name")
            power = st.number_input("Power Rating (Watts)", 1, 10000, 100)

        with c2:
            hours = st.number_input("Daily Usage (Hours)", 0.0, 24.0, 5.0)
            days = st.number_input("Usage Days", 1, 365, 30)
            room = st.selectbox("Location", ["Bedroom", "Living Room", "Kitchen", "Office", "Other"])

        submit = st.form_submit_button("＋ Add Appliance")

        if submit:
            if name.strip():
                st.session_state.appliances.append({
                    "name": name.strip(),
                    "power": power,
                    "hours": hours,
                    "days": days,
                    "room": room,
                    "on": False
                })
                st.success("Appliance added successfully!")
                st.rerun()
            else:
                st.warning("Enter an appliance name.")

    st.markdown("---")
    st.markdown("### Your Connected Appliances")

    for i, a in enumerate(st.session_state.appliances):
        c1, c2, c3, c4 = st.columns([2, 1, 1, 1])

        c1.write(f"**🔌 {a['name']}**")
        c1.caption(f"{a['room']} | {a['power']} W")
        c2.write(f"{energy(a):.2f} kWh")

        new_state = c3.toggle("Power", value=a["on"], key=f"power_{i}")
        st.session_state.appliances[i]["on"] = new_state

        if c4.button("Remove", key=f"delete_{i}"):
            st.session_state.appliances.pop(i)
            st.rerun()

# =============== SMART GADGETS ===============
elif page == "Smart Gadgets":

    header("📡 Smart Gadgets", "Virtual IoT device monitoring laboratory")

    st.info("These are software simulations. No physical sensors are connected.")

    st.markdown("### Available Virtual Devices")

    gadgets = [
        ("⚡", "Digital Energy Meter", "Voltage, current and power monitoring"),
        ("🌡️", "Temperature Sensor", "Equipment temperature monitoring"),
        ("🔋", "Battery Monitor", "Battery charge and discharge simulation"),
        ("💡", "Smart Lighting", "Automatic lighting control"),
        ("🌀", "Motor Monitor", "Motor operating status"),
        ("🔌", "Smart Plug", "Remote appliance switching")
    ]

    for i in range(0, len(gadgets), 3):
        cols = st.columns(3)
        for j, col in enumerate(cols):
            if i + j < len(gadgets):
                icon, title, desc = gadgets[i+j]
                with col:
                    st.markdown(
                        f"<div class='card'><h2>{icon}</h2>"
                        f"<b>{title}</b><br>"
                        f"<span class='small-label'>{desc}</span><br><br>"
                        f"<span class='status'>● SIMULATED DEVICE</span></div>",
                        unsafe_allow_html=True
                    )

    st.markdown("### Sensor Simulator")

    s1, s2 = st.columns(2)

    with s1:
        temperature = st.slider("Equipment Temperature (°C)", 0, 120, 35)
        battery = st.slider("Battery Level (%)", 0, 100, 85)

    with s2:
        st.metric("Temperature", f"{temperature} °C")
        st.metric("Battery Level", f"{battery}%")

    if temperature > 70:
        st.error("High temperature warning!")
    else:
        st.success("Temperature within the selected safe range.")

    st.progress(battery)

# =============== ANALYTICS ===============
elif page == "Energy Analytics":

    header("📊 Energy Analytics", "Understand your electricity consumption")

    if appliances:
        df = pd.DataFrame(appliances)
        df = df[df["on"]==True].copy()
        df["Energy (kWh)"] = df.apply(energy, axis=1)
        df["Cost (₹)"] = df["Energy (kWh)"] * st.session_state.rate

        c1, c2 = st.columns(2)

        with c1:
            st.markdown("### Energy by Appliance")
            st.bar_chart(df.set_index("name")["Energy (kWh)"])

        with c2:
            st.markdown("### Cost by Appliance")
            st.bar_chart(df.set_index("name")["Cost (₹)"])

        st.markdown("### Detailed Consumption Table")
        st.dataframe(df, use_container_width=True)

        st.metric("Total Estimated Energy", f"{df['Energy (kWh)'].sum():.2f} kWh")
        st.metric("Total Estimated Cost", f"₹{df['Cost (₹)'].sum():.2f}")

    else:
        st.warning("Add appliances to view analytics.")

# =============== AI INSIGHTS ===============
elif page == "AI Insights":

    header("🧠 Energy Intelligence", "Rule-based energy anomaly analysis")

    st.info("Prototype analysis using predefined rules. This is not a trained AI model.")

    if appliances:
        for a in appliances:
            e = energy(a)

            st.markdown(f"#### 🔌 {a['name']}")

            if a["hours"] >= 20:
                st.error("High usage detected: operating time is 20 hours or more per day.")
            elif a["power"] >= 2000:
                st.warning("High power rating: check whether this appliance needs special monitoring.")
            elif e >= 100:
                st.warning("High monthly energy consumption detected.")
            else:
                st.success("No unusual usage detected by the current rules.")

    st.markdown("---")
    st.markdown("### Energy Health Score")

    if total_energy < 100:
        score = 95
    elif total_energy < 250:
        score = 80
    elif total_energy < 500:
        score = 65
    else:
        score = 40

    st.metric("Estimated Efficiency Score", f"{score}/100")
    st.progress(score / 100)

# =============== SAVINGS ===============
elif page == "Savings Simulator":

    header("💡 Energy Savings Simulator", "Explore electricity-saving opportunities")

    reduction = st.slider("Reduce appliance usage by (%)", 0, 90, 20)

    new_energy = total_energy * (1 - reduction / 100)
    new_bill = new_energy * st.session_state.rate

    saved_energy = total_energy - new_energy
    saved_money = total_bill - new_bill

    c1, c2, c3 = st.columns(3)
    c1.metric("Current Bill", f"₹{total_bill:.2f}")
    c2.metric("New Estimated Bill", f"₹{new_bill:.2f}")
    c3.metric("Potential Savings", f"₹{saved_money:.2f}")

    st.markdown("### Your Energy Saving Potential")
    st.progress(reduction / 100)

    st.success(f"Potential energy saving: {saved_energy:.2f} kWh")

    carbon = saved_energy * 0.716
    st.metric("Estimated CO₂ Reduction", f"{carbon:.2f} kg")

    st.caption("Carbon estimate uses an illustrative emission factor, not a verified grid-specific value.")

# =============== POWER QUALITY ===============
elif page == "Power Quality":

    header("⚙️ Power Quality", "Electrical parameter analysis laboratory")

    c1, c2 = st.columns(2)

    with c1:
        voltage = st.number_input("Voltage (V)", 0.0, 500.0, 230.0)
        current = st.number_input("Current (A)", 0.0, 100.0, 2.5)

    with c2:
        frequency = st.number_input("Frequency (Hz)", 0.0, 100.0, 50.0)
        pf = st.slider("Power Factor", 0.0, 1.0, 0.90)

    apparent_power = voltage * current
    real_power = apparent_power * pf

    st.markdown("---")

    p1, p2, p3 = st.columns(3)
    p1.metric("Apparent Power", f"{apparent_power:.2f} VA")
    p2.metric("Real Power", f"{real_power:.2f} W")
    p3.metric("Reactive Power", f"{(apparent_power**2-real_power**2)**0.5:.2f} VAR")

    if voltage < 207 or voltage > 253:
        st.warning("Voltage outside illustrative 230 V ±10% range.")
    else:
        st.success("Voltage within illustrative range.")

    if frequency < 49.5 or frequency > 50.5:
        st.warning("Frequency outside illustrative 50 Hz ±0.5 Hz range.")
    else:
        st.success("Frequency within illustrative range.")

    st.caption("Values are manually entered. This is not a live power-quality instrument.")

# =============== SYSTEM INFORMATION ===============
elif page == "System Information":

    header("🖥️ System Information", "SmartEnergy platform overview")

    st.markdown("### Project Overview")

    st.write(
        "SmartEnergy is a software-based electricity consumption "
        "monitoring and management prototype. It provides appliance "
        "management, energy analytics, power-quality calculations "
        "and simulated IoT monitoring."
    )

    st.markdown("### Technology Stack")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- Pandas")
    st.write("- Interactive data visualisation")

    st.markdown("### Future Hardware Integration")

    st.write("- ESP32 IoT controller")
    st.write("- PZEM-004T energy meter")
    st.write("- Current and voltage sensors")
    st.write("- Temperature sensors")
    st.write("- Relay-based appliance control")

    st.markdown("---")
    st.caption("SmartEnergy | Educational E&TC Project")
    st.caption("Developed as a software-first prototype.")