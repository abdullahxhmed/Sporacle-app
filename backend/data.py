# backend/data.py
import random

MOCK_METRICS = [
    {
        "id": "temp",
        "label": "Temperature",
        "value": 22.5,
        "unit": "°C",
        "status": "normal",
        "history": [21, 21.5, 22, 22.2, 22.5, 22.5, 22.4, 22.5],
    },
    {
        "id": "humidity",
        "label": "Humidity %RH",
        "value": 78,
        "unit": "%",
        "status": "warning",
        "history": [85, 84, 82, 80, 79, 78, 78, 78],
    },
    {
        "id": "co2",
        "label": "CO2",
        "value": 850,
        "unit": "ppm",
        "status": "normal",
        "history": [800, 810, 820, 830, 840, 850, 850, 850],
    },
    {
        "id": "aer",
        "label": "Air Flow (ACH)",
        "value": 12.4,
        "unit": "ACH",
        "status": "normal",
        "history": [12, 12, 12, 12.2, 12.4, 12.4, 12.4, 12.4],
        "isFan": True,
        "isActive": True,
    },
]

MOCK_ALERTS = [
    {
        "id": "a1",
        "chamber": "Chamber 1 - Shiitake",
        "timestamp": "10:42 AM",
        "message": "Humidity dropped below 80%",
        "action": "Run misting system for 12 mins",
        "severity": "warning",
    },
    {
        "id": "a2",
        "chamber": "Chamber 3 - Button",
        "timestamp": "09:15 AM",
        "message": "CO2 Levels Critical (>1200ppm)",
        "action": "Check ventilation intake fans",
        "severity": "critical",
    },
]

MOCK_TASKS = [
    {
        "id": "t1",
        "title": "Fix Fan",
        "location": "Chamber 2",
        "status": "PENDING",
        "timestamp": "2h ago",
        "description": "Main intake fan making noise. Check bearings.",
    },
    {
        "id": "t2",
        "title": "Misting Cycle",
        "location": "Chamber 3",
        "status": "IN_PROGRESS",
        "timestamp": "15m ago",
        "description": "Manual misting required due to sensor calibration.",
    },
]

def generate_trend(base: float, variance: float):
    return [
        {"time": f"{i}:00", "value": base + (random.random() * variance) - (variance / 2)}
        for i in range(24)
    ]

TRENDS_DATA = [
    {
        "id": "temp",
        "title": "Temperature",
        "unit": "°C",
        "color": "#10B981",
        "optimalMin": 21,
        "optimalMax": 24,
        "data": generate_trend(22.5, 3),
    },
    {
        "id": "humidity",
        "title": "Humidity",
        "unit": "%",
        "color": "#1E88E5",
        "optimalMin": 80,
        "optimalMax": 90,
        "data": [
            {**d, "value": d["value"] - 15} if i > 18 else d
            for i, d in enumerate(generate_trend(82, 10))
        ],
    },
    {
        "id": "co2",
        "title": "CO2 Levels",
        "unit": "ppm",
        "color": "#F59E0B",
        "optimalMin": 600,
        "optimalMax": 1000,
        "data": generate_trend(850, 100),
    },
    {
        "id": "airflow",
        "title": "Air Flow",
        "unit": "ACH",
        "color": "#8B5CF6",
        "optimalMin": 10,
        "optimalMax": 15,
        "data": generate_trend(12, 1),
    },
]

SPORCBOT_CONTEXT = {
    "date": "Saturday, November 29, 2025",
    "chamberId": "FZ-402",
    "variety": "Oyster (Pleurotus)",
    "phase": "Pinning",
    "sensors": {"temp": 25.1, "humidity": 75, "co2": 1250, "airflow": 250},
    "thresholds": {
        "temp": {"min": 10, "max": 24, "ideal": 18},
        "humidity": {"min": 85, "max": 95, "ideal": 90},
        "co2": {"min": 400, "max": 1000, "ideal": 700},
    },
}

def generate_sporcbot_response(user_message: str) -> str:
    msg = user_message.lower()
    ctx = SPORCBOT_CONTEXT

    if any(k in msg for k in ["status", "health", "how is", "check"]):
        issues = []
        if ctx["sensors"]["co2"] > ctx["thresholds"]["co2"]["max"]:
            issues.append(f"CO2 is critically high ({ctx['sensors']['co2']} PPM) for the Pinning phase (Target: <1000).")
        if ctx["sensors"]["humidity"] < ctx["thresholds"]["humidity"]["min"]:
            issues.append(f"Humidity is too low ({ctx['sensors']['humidity']}%) for pinning (Target: >85%).")
        if ctx["sensors"]["temp"] > ctx["thresholds"]["temp"]["max"]:
            issues.append(f"Temperature is slightly elevated ({ctx['sensors']['temp']}°C).")

        if issues:
            return f"Analysis for Chamber {ctx['chamberId']} ({ctx['variety']}):\n\n" + "\n".join(issues) + "\n\nRecommended Action: Increase fresh air exchange (FAE) immediately to lower CO2, and increase misting duration to correct humidity."
        return f"Chamber {ctx['chamberId']} is currently within optimal parameters for {ctx['variety']} in the {ctx['phase']} phase."

    if "co2" in msg:
        diff = ctx["sensors"]["co2"] - ctx["thresholds"]["co2"]["max"]
        status = f"above target by {diff} PPM" if diff > 0 else "optimal"
        return f"Current CO2: {ctx['sensors']['co2']} PPM. This is {status}. High CO2 during pinning causes long, spindly stems. Increase airflow immediately."

    if "humidity" in msg or "rh" in msg:
        return f"Current Humidity: {ctx['sensors']['humidity']}%. This is suboptimal for {ctx['phase']} (Target: 90-95%). Risk of pin aborts is high. Please verify the misting nozzles in sector 2."

    if "temp" in msg:
        return f"Current Temp: {ctx['sensors']['temp']}°C. It is slightly above the ideal range (10-24°C) for Oysters. Consider lowering ambient temperature to encourage robust fruiting body formation."

    if any(k in msg for k in ["predict", "future", "trend"]):
        return "Linear Regression models indicate a trend of rising CO2 (+50 PPM/10min). Without intervention, CO2 will breach 1500 PPM within 45 minutes, risking suffocation of pins."

    if any(k in msg for k in ["contam", "mold", "clean"]):
        return "Isolation Forest model check: Normal. No multivariate anomalies detected that suggest contamination (\"Silent Killer\"). Regular visual inspection is still recommended."

    if any(k in msg for k in ["hello", "hi", "hey"]):
        return f"Hello. I am Sporcbot. I am currently monitoring Chamber {ctx['chamberId']}. Current phase: {ctx['phase']}. How can I assist with the environmental regulation?"

    return "I understand. Based on current sensor data, please monitor the CO2 and Humidity levels closely. Would you like me to generate a maintenance task for the airflow system?"

TOTAL_STATS_HISTORY = {
    "day": [
        {"name": "06:00", "production": 40, "inventory": 240},
        {"name": "10:00", "production": 85, "inventory": 220},
        {"name": "14:00", "production": 120, "inventory": 180},
        {"name": "18:00", "production": 90, "inventory": 260},
    ],
    "month": [
        {"name": "Wk 1", "production": 2000, "inventory": 5000},
        {"name": "Wk 2", "production": 2400, "inventory": 4800},
        {"name": "Wk 3", "production": 2100, "inventory": 5200},
        {"name": "Wk 4", "production": 2800, "inventory": 4500},
    ],
    "year": [
        {"name": "Q1", "production": 12000, "inventory": 8000},
        {"name": "Q2", "production": 15000, "inventory": 7500},
        {"name": "Q3", "production": 18000, "inventory": 9000},
        {"name": "Q4", "production": 22000, "inventory": 8500},
    ],
}

MUSHROOM_VARIETIES = [
    {"name": 'Oyster', "production": 1200, "inventory": 300},
    {"name": 'Button', "production": 2400, "inventory": 800},
    {"name": 'Shiitake', "production": 1500, "inventory": 450},
    {"name": 'Milky', "production": 800, "inventory": 150},
    {"name": 'Lion\'s Mane', "production": 600, "inventory": 100},
    {"name": 'Enoki', "production": 900, "inventory": 200},
    {"name": 'Portobello', "production": 1100, "inventory": 350},
]
