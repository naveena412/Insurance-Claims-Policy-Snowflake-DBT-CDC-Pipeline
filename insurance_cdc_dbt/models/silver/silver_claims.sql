{{ config(materialized='table', schema='SILVER') }}

WITH ranked_claims AS (
    SELECT
        TRIM(claim_id) AS claim_id,
        TRIM(policy_id) AS policy_id,
        UPPER(TRIM(claim_type)) AS claim_type,
        claim_date,
        UPPER(TRIM(claim_status)) AS claim_status,
        claim_amount::NUMBER(12,2) AS claim_amount,
        approved_amount::NUMBER(12,2) AS approved_amount,
        updated_at,
        _ingested_at,
        _source_file,
        _source_row_number,
        ROW_NUMBER() OVER (
            PARTITION BY TRIM(claim_id)
            ORDER BY updated_at DESC, _source_file DESC, _source_row_number DESC
        ) AS rn
    FROM {{ source('bronze', 'raw_claims') }}
    WHERE claim_id IS NOT NULL
)

SELECT
    claim_id,
    policy_id,
    claim_type,
    claim_date,
    claim_status,
    claim_amount,
    approved_amount,
    updated_at,
    _ingested_at,
    _source_file,
    _source_row_number
FROM ranked_claims
WHERE rn = 1