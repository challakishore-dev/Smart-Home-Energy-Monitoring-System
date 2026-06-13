<div align="center">

# ⚡🏠 SMART HOME ENERGY MONITORING SYSTEM

### Real-Time IoT Energy Analytics Platform Using ESP32, MQTT, Streamlit, Grafana & Home Assistant

![IoT](https://img.shields.io/badge/IoT-ESP32-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10-green?style=for-the-badge)
![MQTT](https://img.shields.io/badge/MQTT-Protocol-orange?style=for-the-badge)
![Grafana](https://img.shields.io/badge/Grafana-Dashboard-red?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-Analytics-success?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Industry_Ready-brightgreen?style=for-the-badge)

### 🚀 Complete IoT-Based Energy Monitoring, Analytics & Automation System

**Monitor • Analyze • Optimize • Save Energy**

</div>

---

# 🌟 PROJECT OVERVIEW

The Smart Home Energy Monitoring System is an Industry-Oriented IoT Solution designed to continuously monitor electricity consumption, estimate energy costs, detect abnormal power usage, generate intelligent alerts, and provide real-time analytics through interactive dashboards.

The system collects voltage and current readings from sensors connected to an ESP32 microcontroller. The collected data is processed to calculate power consumption, energy usage, and estimated electricity costs. The information is transmitted through MQTT and displayed on cloud dashboards such as Grafana, Home Assistant, Streamlit, ThingSpeak, and Blynk.

This project demonstrates Embedded Systems, IoT Communication, Cloud Integration, Energy Analytics, Dashboard Development, Automation, and Data Visualization.

---

# 🎯 PROBLEM STATEMENT

Most homeowners only receive a monthly electricity bill without understanding:

• Which appliances consume the most energy

• When peak energy consumption occurs

• Why electricity costs increase

• How much standby devices consume

• How energy can be optimized

This project solves these problems by providing:

✅ Real-Time Monitoring

✅ Historical Analytics

✅ Cost Estimation

✅ Smart Alerts

✅ Energy Optimization

✅ Cloud Dashboard Visualization

---

# 🔥 KEY FEATURES

## ⚡ Real-Time Monitoring

Monitor:

• Voltage (V)

• Current (A)

• Power (W)

• Energy (kWh)

• Estimated Cost (₹)

• Alert Status

---

## 📊 Advanced Dashboard

Interactive Visualizations:

• Live Power Usage

• Daily Consumption

• Weekly Trends

• Monthly Reports

• Cost Analysis

• Energy Distribution

---

## 🚨 Smart Alerts

Generate notifications when:

• Power exceeds threshold

• Overload detected

• Abnormal energy usage found

• Appliance left running

• Electricity cost crosses limit

---

## ☁ Cloud Connectivity

Supports:

• MQTT

• Grafana

• Home Assistant

• ThingSpeak

• Blynk

• Streamlit

---

## 📈 Historical Analytics

Track:

• Hourly Consumption

• Daily Energy Usage

• Weekly Trends

• Monthly Reports

• Cost Forecasting

---

# 🏗 SYSTEM ARCHITECTURE

```text
Current Sensor
      │
      ▼
Voltage Sensor
      │
      ▼
ESP32 Controller
      │
      ▼
Energy Calculation Engine
      │
      ▼
MQTT Broker
      │
      ▼
Cloud Database
      │
      ▼
Dashboard Layer
      │
      ▼
Alert Engine
      │
      ▼
User Notification
```

---

# ⚙ WORKFLOW

```text
Current Sensor
      ↓
ESP32
      ↓
Energy Calculation
      ↓
MQTT
      ↓
Dashboard
      ↓
Alert Engine
      ↓
Energy Reports
```

---

# 💼 INDUSTRY APPLICATIONS

## 🏠 Smart Homes

• Appliance Monitoring

• Energy Optimization

• Cost Reduction

• Smart Automation

---

## 🏢 Commercial Buildings

• Floor-wise Monitoring

• Tenant Billing

• Energy Auditing

• Consumption Analysis

---

## 🏭 Manufacturing Industries

• Equipment Monitoring

• Predictive Maintenance

• Load Management

• Operational Analytics

---

## ☀ Solar Energy Companies

• Solar Performance Tracking

• Net Metering

• ROI Monitoring

• Renewable Energy Analytics

---

## ⚡ Energy Management Companies

• Smart Metering

• Demand Forecasting

• Consumption Analytics

• Utility Optimization

---

# 🛠 TECHNOLOGY STACK

| Layer | Technology |
|---------|-----------|
| Microcontroller | ESP32 |
| Current Sensor | ACS712 |
| Voltage Sensor | ZMPT101B |
| Communication | MQTT |
| Backend | Python |
| Dashboard | Streamlit |
| Database | CSV / InfluxDB |
| Visualization | Grafana |
| Automation | Home Assistant |
| Cloud Platform | ThingSpeak |
| Mobile Dashboard | Blynk |

---

# 📂 PROJECT STRUCTURE

```text
Smart-Home-Energy-Monitoring-System/

│
├── arduino_code/
│   ├── esp32_energy_monitor.ino
│
├── python_simulation/
│   ├── simulator.py
│
├── dashboard/
│   ├── streamlit_dashboard.py
│
├── data/
│   ├── energy_data.csv
│
├── outputs/
│   ├── screenshots/
│
├── reports/
│   ├── energy_report.pdf
│
├── images/
│   ├── architecture.png
│
├── docs/
│   ├── project_documentation.pdf
│
├── requirements.txt
│
├── README.md
│
└── main.py
```

---

# 🔌 HARDWARE COMPONENTS

### ESP32

Wi-Fi-enabled microcontroller responsible for data acquisition and IoT communication.

### ACS712 Current Sensor

Measures current consumption of appliances.

### Voltage Sensor Module

Measures supply voltage.

### Relay Module

Controls appliances remotely.

### OLED/LCD Display

Displays local energy information.

### Buzzer

Generates alert notifications.

### LEDs

Status indicators.

### Wi-Fi Module

Provides cloud connectivity.

---

# ⚡ POWER CALCULATION

Formula:

Power (Watts) = Voltage × Current

Example:

Voltage = 230V

Current = 5A

Power = 230 × 5

Power = 1150W

---

# ⚡ ENERGY CALCULATION

Formula:

Energy (kWh) = Power (kW) × Time (Hours)

Example:

Power = 1kW

Time = 5 Hours

Energy = 1 × 5

Energy = 5 kWh

---

# 💰 COST CALCULATION

Formula:

Cost = Energy × Tariff

Example:

Energy = 5 kWh

Tariff = ₹8

Cost = ₹40

---

# 📊 DASHBOARD METRICS

Live Dashboard Includes:

✅ Voltage

✅ Current

✅ Power

✅ Energy

✅ Cost

✅ Alerts

✅ Daily Usage

✅ Weekly Usage

✅ Monthly Usage

✅ Energy Trends

---

# 🚨 ALERT CONDITIONS

```python
if power > threshold:
    alert = "HIGH POWER CONSUMPTION"
else:
    alert = "NORMAL"
```

---

# ☁ MQTT TOPICS

```text
home/energy/node1/current

home/energy/node1/voltage

home/energy/node1/power

home/energy/node1/energy

home/energy/node1/cost

home/energy/node1/alert
```

---

# 📈 GRAFANA DASHBOARD PANELS

• Voltage Gauge

• Current Gauge

• Power Gauge

• Energy Chart

• Cost Analysis

• Daily Usage

• Monthly Usage

• Alert History

---

# 📋 REPORT GENERATION

Generated Reports Include:

• Timestamp

• Voltage

• Current

• Power

• Energy

• Cost

• Alert Status

Formats:

✅ CSV

✅ PDF

---

# 📸 SCREENSHOT CHECKLIST

Capture:

✅ Project Folder

✅ Circuit Diagram

✅ ESP32 Hardware

✅ Sensor Output

✅ MQTT Dashboard

✅ Grafana Dashboard

✅ Streamlit Dashboard

✅ Alert Screen

✅ CSV Logs

✅ PDF Report

✅ GitHub Repository

---

# 🚀 GITHUB REPOSITORY DETAILS

## Repository Name

Smart-Home-Energy-Monitoring-System

---

## Repository Description

Industry-Oriented IoT Smart Home Energy Monitoring System using ESP32, MQTT, Grafana, Home Assistant, Streamlit, and Python for Real-Time Energy Analytics, Cost Estimation, Alert Generation, and Smart Energy Optimization.

---

## GitHub Topics

```text
iot
esp32
arduino
mqtt
streamlit
grafana
python
home-assistant
energy-monitoring
energy-analytics
dashboard
automation
smart-home
internet-of-things
embedded-systems
cloud-computing
data-analytics
final-year-project
industry-project
smart-meter
```

---

# 💼 RESUME DESCRIPTION

Developed a complete IoT-Based Smart Home Energy Monitoring System using ESP32, MQTT, Python, Streamlit, Grafana, and Home Assistant. Implemented real-time monitoring of electrical parameters, energy analytics, cost estimation, alert generation, cloud dashboards, and historical reporting. Designed a scalable architecture supporting smart homes, commercial buildings, and industrial energy management applications.

---

# 🎤 INTERVIEW ANSWER

## Explain Your Project

The Smart Home Energy Monitoring System is an IoT-based platform that continuously monitors electricity consumption using current and voltage sensors connected to an ESP32 microcontroller. The system calculates power, energy usage, and electricity costs in real time and transmits the data through MQTT to cloud dashboards such as Grafana, Home Assistant, and Streamlit. It generates alerts for abnormal power consumption and provides historical analytics to help users optimize energy usage and reduce electricity bills. The project demonstrates embedded systems, IoT communication, cloud integration, dashboard development, automation, and data analytics skills.

---

# 🏆 PROJECT OUTCOMES

✅ Real-Time Energy Monitoring

✅ Electricity Cost Estimation

✅ Smart Alert Generation

✅ Cloud Dashboard Visualization

✅ Historical Energy Analytics

✅ IoT Communication

✅ Embedded Systems Development

✅ Industry-Oriented Architecture

✅ Portfolio Ready

✅ Resume Ready

✅ Placement Ready

---

<div align="center">

# ⭐ STAR THIS REPOSITORY IF YOU LIKE IT ⭐

## ⚡ Smart Home Energy Monitoring System

### Built with ESP32 • MQTT • Streamlit • Grafana • Home Assistant

### 🚀 Industry Ready • Portfolio Ready • Placement Ready

</div>
