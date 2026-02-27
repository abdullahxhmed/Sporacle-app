# Sporacle 🌱🍄

Sporacle is a comprehensive, AI-powered Full-Stack monitoring and management platform engineered specifically for commercial mushroom agriculture. It merges real-time environmental tracking with predictive machine learning to assure optimal crop yields, preemptive anomaly detection, and automated task management.

## 🌟 Key Features

### 📊 Real-Time Environmental Dashboard
A beautiful, highly-responsive React frontend that visualizes live sensor data for multiple mushroom grow chambers. Track critical growth parameters like:
- **Temperature & Humidity:** Ensuring optimal ranges to prevent pin aborts.
- **CO2 Levels:** Monitoring fresh air exchange (FAE) rates.
- **Airflow Speed (ACH):** Maintaining proper ventilation.

### 🤖 Sporcbot: AI Mycologist Assistant
An integrated AI chatbot (`Sporcbot`) directly accesses your chamber's live telemetries to provide intelligent, contextual guidance. Sporcbot can:
- Instantly diagnose sub-optimal environmental conditions based on exact mushroom strains and their current growth phase (e.g., Pinning vs. Fruiting).
- Prescribe immediate actionable solutions (e.g., *"Increase misting duration to correct humidity"*).
- Warn operators about dangerous trends before they become critical.

### 🧠 Predictive Machine Learning Pipeline
Sporacle doesn't just monitor the present; it predicts the future. Powered by a seamless **FastAPI Python backend**, Sporacle hosts a trained Scikit-Learn Machine Learning model (`mushroom_yield_model.pkl`) that ingests environmental matrices (Temperature, Humidity, Light Intensity, Substrate Moisture, Water Quality) to predict harvest yields, allowing farmers to forecast production accurately.

### 🚀 Full-Stack Architecture
- **Frontend (React + Vite + Tailwind CSS + Framer Motion):** A stunning, modern, glassmorphism-inspired UI featuring 3D tilt effects, dark mode support, and interactive Recharts data visualization.
- **Backend (Python FastAPI + Uvicorn + Pandas):** A high-performance asynchronous API server that dynamically serves telemetry data, manages Sporcbot interactions, and executes complex ML yield predictions.

## 🛠️ Getting Started Locally

Sporacle is designed to be developer-friendly and boots up effortlessly.

1. Ensure you have Node.js and Python installed.
2. Run the provided launch script in the root directory:
   - On Windows: Right click `start.ps1` and select **"Run with PowerShell"**.
3. Two separate servers will launch automatically:
   - **Frontend UI:** `http://localhost:3000`
   - **Backend API:** `http://localhost:8000`

## 🏭 The Future of Fungi Farming
Sporacle takes the guesswork out of mycology. By combining real-time hardware telemetry with predictive AI analytics, Sporacle ensures that commercial growers maximize their yields, prevent costly contamination outbreaks, and scale their operations efficiently.
