{{ config(materialized='table', schema='GOLD') }}

SELECT
    p.policy_id,
    p.policyholder_id,
    ph.full_name AS policyholder_name,
    ph.customer_tier,
    p.policy_type,
    p.policy_status,
    p.start_date,
    p.end_date,
    p.coverage_limit,
    p.annual_premium,
    p.updated_at AS last_updated_at
FROM {{ ref('silver_policies') }} p
LEFT JOIN {{ ref('silver_policyholders') }} ph
    ON p.policyholder_id = ph.policyholder_id