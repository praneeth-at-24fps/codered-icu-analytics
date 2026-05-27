{{
    config(
        materialized='table',
        schema='gold'
    )
}}

WITH enriched AS (
    SELECT * 
    FROM {{ ref('int_encounters_enriched') }}
),

conditions AS (
    SELECT
        condition_key,
        condition_description
    FROM {{ ref('dim_conditions') }}
),

final AS (
    SELECT
        -- =========================
        -- KEYS
        -- =========================

        -- Surrogate Key (Fact PK)
        {{ dbt_utils.generate_surrogate_key(['e.encounter_id']) }} AS encounter_key,

        -- Natural Key
        e.encounter_id,

        -- Foreign Keys
        {{ dbt_utils.generate_surrogate_key(['e.patient_id']) }} AS patient_key,
        c.condition_key,

        -- Date Key
        TO_NUMBER(TO_CHAR(e.encounter_start_date, 'YYYYMMDD')) AS encounter_date_key,

        -- =========================
        -- TIMESTAMPS
        -- =========================
        e.encounter_start_timestamp,
        e.encounter_end_timestamp,

        -- =========================
        -- DEGENERATE DIMENSIONS
        -- =========================
        e.encounter_class,
        e.encounter_description,

        -- =========================
        -- MEASURES (ADDITIVE)
        -- =========================
        e.length_of_stay_hours,
        e.length_of_stay_days,
        e.base_cost,
        e.total_cost,
        e.insurance_coverage,
        e.patient_out_of_pocket,

        -- =========================
        -- SEMI-ADDITIVE
        -- =========================
        e.patient_age,
        e.days_since_last_encounter,

        -- =========================
        -- FLAGS
        -- =========================
        e.is_30day_readmission,
        e.is_extended_stay,
        e.is_high_cost,

        -- =========================
        -- METADATA
        -- =========================
        CURRENT_TIMESTAMP() AS dbt_updated_at,
        CURRENT_TIMESTAMP() AS record_created_at

    FROM enriched e
    LEFT JOIN conditions c
        ON e.reason_description = c.condition_description
)

SELECT * FROM final
