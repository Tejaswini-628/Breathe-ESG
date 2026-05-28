# Data Sources & Assumptions (SOURCES.md)

## SAP Data

Assumed SAP exports fuel/procurement data in CSV format with fields like quantity, fuel type, and location.

## Utility Data

Based on typical electricity bills which include:

* kWh consumption
* billing period
* meter ID

## Travel Data

Simulated API-based input (similar to SAP Concur) using JSON format.

## Emission Factors

Used simplified standard values:

* Diesel: 2.68 kg CO2 per liter
* Electricity: 0.82 kg CO2 per kWh
* Travel: 0.15 kg CO2 per km

## Assumptions

* Data is provided in basic structured format
* Location is available for all records
* Units are consistent per source
