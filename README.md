# ESG Data Pipeline Backend (Breathe ESG Assignment)

## Overview

This project implements a backend system for ingesting, normalizing, validating, and reviewing ESG (Environmental, Social, Governance) data from multiple real-world sources such as SAP, Utility systems, and Travel platforms.

The system is designed to handle realistic data formats, apply emission calculations, detect anomalies, and enable analyst review workflows before data is finalized for audit.

---

## Key Features

### 🔌 Data Ingestion

* SAP (Fuel / Procurement data via CSV-like input)
* Utility (Electricity usage data)
* Travel (Flight / transport data via JSON)

### 🔄 Data Normalization

* Converts heterogeneous input formats into a unified schema (`NormalizedRecord`)
* Standardizes units (liters, kWh, km)

### 🌍 Emission Calculations

* Applies emission factors:

  * Fuel → 2.68 kg CO₂ / liter
  * Electricity → 0.82 kg CO₂ / kWh
  * Travel → 0.15 kg CO₂ / km

### ⚠️ Anomaly Detection

* Automatically flags:

  * Zero values
  * Unusually high values

### 👨‍💼 Review Workflow

* Each record goes through:

  * Pending → Approved /
