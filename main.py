
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

st.set_page_config(page_title="Smart Home Energy Monitoring", layout="wide")
st.title("🏠 Smart Home Energy Monitoring System")

voltage = st.slider("Voltage (V)", 200, 250, 230)
current = st.slider("Current (A)", 0.0, 20.0, 5.0)
rate = st.number_input("Electricity Rate (₹/kWh)", value=8.0)

power = voltage * current
energy = power / 1000
cost = energy * rate

c1,c2,c3,c4 = st.columns(4)
c1.metric("Voltage", f"{voltage} V")
c2.metric("Current", f"{current:.2f} A")
c3.metric("Power", f"{power:.2f} W")
c4.metric("Cost/hr", f"₹{cost:.2f}")

data = pd.DataFrame({
    "Time": pd.date_range(end=datetime.now(), periods=24, freq="h"),
    "Power(W)": np.random.randint(100, 1500, 24)
})
st.line_chart(data.set_index("Time"))

if power > 2000:
    st.error("High Consumption Alert!")
else:
    st.success("Normal Usage")

st.dataframe(data)
