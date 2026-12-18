{{ config(materialized='table', schema='GOLD') }}

SELECT
    policyholder_id,
    full_name,
    email,
    customer_tier,
    city,
    state,
    postal_code,
    updated_at AS last_updated_at
FROM {{ ref('silver_policyholders') }}