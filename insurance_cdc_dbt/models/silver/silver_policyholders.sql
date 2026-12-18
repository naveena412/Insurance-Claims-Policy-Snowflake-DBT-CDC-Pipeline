{{ config(materialized='table', schema='SILVER') }}

WITH ranked_policyholders AS (
    SELECT
        TRIM(policyholder_id) AS policyholder_id,
        TRIM(full_name) AS full_name,
        LOWER(TRIM(email)) AS email,
        UPPER(TRIM(customer_tier)) AS customer_tier,
        TRIM(city) AS city,
        UPPER(TRIM(state)) AS state,
        TRIM(postal_code) AS postal_code,
        updated_at,
        _ingested_at,
        _source_file,
        _source_row_number,
        ROW_NUMBER() OVER (
            PARTITION BY TRIM(policyholder_id)
            ORDER BY updated_at DESC, _source_file DESC, _source_row_number DESC
        ) AS rn
    FROM {{ source('bronze', 'raw_policyholders') }}
    WHERE policyholder_id IS NOT NULL
)

SELECT
    policyholder_id,
    full_name,
    email,
    customer_tier,
    city,
    state,
    postal_code,
    updated_at,
    _ingested_at,
    _source_file,
    _source_row_number
FROM ranked_policyholders
WHERE rn = 1