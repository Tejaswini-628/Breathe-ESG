# Data Model Design (MODEL.md)

## Overview

The system is designed to ingest ESG data from multiple sources and normalize it into a unified structure for processing and analysis.

## Entities

### 1. Organization

Represents a company using the system. Enables multi-tenancy.

### 2. DataSource

Tracks the origin of data (SAP, Utility, Travel) and ingestion method (CSV/JSON).

### 3. RawData

Stores the original unprocessed data exactly as received. This ensures traceability and auditability.

### 4. NormalizedRecord

Core table that stores cleaned and standardized data across all sources.
Fields include:

* activity_type (fuel, electricity, travel)
* quantity and unit
* emissions
* location
* date

### 5. ReviewState

Tracks the review status of each record:

* Pending
* Approved
* Rejected
* Flagged

### 6. AuditLog (optional)

Tracks changes for audit purposes.

## Normalization Strategy

All incoming data from different formats is converted into a unified schema (NormalizedRecord), enabling consistent processing and reporting.

## Key Design Decisions

* Separation of raw and processed data
* Support for multiple data sources
* Review workflow integration
