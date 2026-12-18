{{ config(materialized='table', schema='GOLD') }}

SELECT
    c.claim_id,
    c.policy_id,
    pol.policyholder_id,
    c.claim_type,
    c.claim_date,
    c.claim_status,
    c.claim_amount,
    c.approved_amount,
    (c.claim_amount - COALESCE(c.approved_amount, 0))::NUMBER(12,2) AS unapproved_amount,
    c.updated_at AS last_updated_at
FROM {{ ref('silver_claims') }} c
LEFT JOIN {{ ref('silver_policies') }} pol
    ON c.policy_id = pol.policy_id