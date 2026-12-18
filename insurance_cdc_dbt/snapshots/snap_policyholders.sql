{% snapshot snap_policyholders %}

{{
    config(
        target_database='INSURANCE_DB',
        target_schema='SNAPSHOTS',
        unique_key='policyholder_id',
        strategy='timestamp',
        updated_at='updated_at',
        invalidate_hard_deletes=True
    )
}}

SELECT
    policyholder_id,
    full_name,
    email,
    customer_tier,
    city,
    state,
    postal_code,
    updated_at
FROM {{ ref('silver_policyholders') }}

{% endsnapshot %}