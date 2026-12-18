{{ config(materialized='table', schema='SILVER') }}

WITH ranked_policies AS (
    SELECT
        TRIM(policy_id) AS policy_id,
        TRIM(policyholder_id) AS policyholder_id,
        UPPER(TRIM(policy_type)) AS policy_type,
        UPPER(TRIM(policy_status)) AS policy_status,
        start_date,
        end_date,
        coverage_limit::NUMBER(14,2) AS coverage_limit,
        annual_premium::NUMBER(12,2) AS annual_premium,
        updated_at,
        _ingested_at,
        _source_file,
        _source_row_number,
        ROW_NUMBER() OVER (
            PARTITION BY TRIM(policy_id)
            ORDER BY updated_at DESC, _source_file DESC, _source_row_number DESC
        ) AS rn
    FROM {{ source('bronze', 'raw_policies') }}
    WHERE policy_id IS NOT NULL
)

SELECT
    policy_id,
    policyholder_id,
    policy_type,
    policy_status,
    start_date,
    end_date,
    coverage_limit,
    annual_premium,
    updated_at,
    _ingested_at,
    _source_file,
    _source_row_number
FROM ranked_policies
WHERE rn = 1