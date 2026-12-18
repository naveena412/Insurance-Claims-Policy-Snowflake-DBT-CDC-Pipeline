# Insurance Claims & Policy CDC Pipeline (Snowflake + dbt Core)

An end-to-end insurance analytics pipeline built on **Snowflake** and **dbt Core** following a **Medallion Architecture** (Bronze, Silver, Snapshots, Gold) with Change Data Capture (CDC) deduplication, SCD Type-2 historical tracking, and automated data quality tests.

## Architecture Overview

- **Source & Ingestion (`data_generator/`, `raw_data/`, Snowflake `BRONZE`)**: Synthetic Day 1 initial loads and Day 2 CDC delta extracts for policyholders, policies, and claims ingested into `INSURANCE_DB.BRONZE` via `INGEST_WH` (`SYSADMIN`).
- **Silver Layer (`models/silver/`)**: Deduplicated CDC tables (`silver_claims`, `silver_policies`, `silver_policyholders`) materialized in the `SILVER` schema.
- **Snapshots (`snapshots/`)**: SCD Type-2 history tracking (`snap_policies`, `snap_policyholders`) to capture attribute changes over time.
- **Gold Layer (`models/gold/`)**: Dimensional star-schema models (`dim_policies`, `dim_policyholders`, `fct_claims`) materialized in the `GOLD` schema.
- **Schema Routing (`macros/generate_schema_name.sql`)**: Custom macro ensuring models materialize cleanly into `SILVER` and `GOLD` without environment prefixes.
- **Testing (`models/gold/schema.yml`)**: Generic data tests (`not_null`, `unique`, `relationships`) validating primary keys, foreign keys, and referential integrity.

## Repository Structure

```text
Insurance-Claims-Policy-Snowflake-DBT-CDC-Pipeline/
├── .gitignore
├── README.md
├── data_generator/
│   └── generate_insurance_data.py
├── raw_data/
│   ├── day1_initial/
│   └── day2_cdc_delta/
└── insurance_cdc_dbt/
    ├── dbt_project.yml
    ├── README.md
    ├── analyses/
    ├── macros/
    │   └── generate_schema_name.sql
    ├── models/
    │   ├── bronze/
    │   │   └── sources.yml
    │   ├── silver/
    │   │   ├── silver_claims.sql
    │   │   ├── silver_policies.sql
    │   │   └── silver_policyholders.sql
    │   └── gold/
    │       ├── dim_policies.sql
    │       ├── dim_policyholders.sql
    │       ├── fct_claims.sql
    │       └── schema.yml
    ├── seeds/
    ├── snapshots/
    │   ├── snap_policies.sql
    │   └── snap_policyholders.sql
    └── tests/