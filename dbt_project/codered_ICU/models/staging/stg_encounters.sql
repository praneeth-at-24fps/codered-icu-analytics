{{
    config(
        materialized='view'
    )
}}

WITH source AS (
    SELECT * FROM {{ source('bronze', 'encounters_clean') }}
),

cleaned AS (
    SELECT
        -- Primary Key
        id AS encounter_id,
        
        -- Foreign Keys
        patient AS patient_id,
        organization AS organization_id,
        provider AS provider_id,
        payer AS payer_id,
        
        -- Timestamps
        start_time AS encounter_start_timestamp,
        stop_time AS encounter_end_timestamp,
        DATE(start_time) AS encounter_start_date,
        DATE(stop_time) AS encounter_end_date,
        
        -- Length of Stay
        DATEDIFF('hour', start_time, stop_time) AS length_of_stay_hours,
        DATEDIFF('day', start_time, stop_time) AS length_of_stay_days,
        
        -- Classification
        UPPER(TRIM(encounterclass)) AS encounter_class,
        code AS encounter_code,
        TRIM(description) AS encounter_description,
        
        -- Reason
        reasoncode AS reason_code,
        TRIM(reasondescription) AS reason_description,
        
        -- Financial
        COALESCE(base_encounter_cost, 0) AS base_cost,
        COALESCE(total_claim_cost, 0) AS total_cost,
        COALESCE(payer_coverage, 0) AS insurance_coverage,
        COALESCE(total_claim_cost, 0) - COALESCE(payer_coverage, 0) AS patient_out_of_pocket,
        
        -- Flags
        CASE WHEN stop_time IS NULL THEN TRUE ELSE FALSE END AS is_ongoing,
        
        -- Metadata
        CURRENT_TIMESTAMP() AS dbt_updated_at
        
    FROM source
    WHERE id IS NOT NULL
      AND patient IS NOT NULL
      AND start_time IS NOT NULL
)

SELECT * FROM cleaned