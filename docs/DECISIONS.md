# Technical Decisions (DECISIONS.md)

## Ingestion Method Choices

### SAP Data

Used CSV upload because SAP systems commonly export data in CSV/Excel format.

### Utility Data

Used CSV as electricity usage is typically downloaded from utility portals.

### Travel Data

Used JSON format to simulate API-based ingestion (similar to tools like SAP Concur).

## Normalization Approach

All data is transformed into a unified schema to simplify downstream processing and analytics.

## Emission Calculation

Used static emission factors for simplicity:

* Fuel: 2.68
* Electricity: 0.82
* Travel: 0.15

## Validation Strategy

Implemented rule-based validation:

* Zero values → flagged
* Extremely high values → flagged

## Review Workflow

Each record must go through a review process (approve/reject/flag) before final use.
