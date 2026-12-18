{% snapshot snap_policies %}

{{
    config(
        target_database='INSURANCE_DB',
        target_schema='SNAPSHOTS',
        unique_key='policy_id',
        strategy='timestamp',
        updated_at='updated_at',
        invalidate_hard_deletes=True
    )
}}

SELECT
    policy_id,
    policyholder_id,
    policy_type,
    policy_status,
    start_date,
    end_date,
    coverage_limit,
    annual_premium,
    updated_at
FROM {{ ref('silver_policies') }}

{% endsnapshot %}