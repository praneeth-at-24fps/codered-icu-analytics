{{
    config(
        materialized='view'
    )
}}

WITH source AS (
    SELECT * FROM {{ source('bronze', 'conditions_clean') }}
),

cleaned AS (
    SELECT
        -- Surrogate Key (no natural PK)
        {{ dbt_utils.generate_surrogate_key(['system', 'code', 'start_time']) }} AS condition_key,
        
        -- Condition Details
        system AS condition_system,
        code AS condition_code,
        TRIM(description) AS condition_description,
        
        -- Dates
        start_time AS condition_start_date,
        stop_time AS condition_end_date,
        
        -- Duration
        CASE 
            WHEN stop_time IS NOT NULL 
            THEN DATEDIFF('day', start_time, stop_time)
            ELSE DATEDIFF('day', start_time, CURRENT_DATE())
        END AS condition_duration_days,
        
        -- Status
        CASE WHEN stop_time IS NULL THEN TRUE ELSE FALSE END AS is_chronic,
        
        -- Metadata
        CURRENT_TIMESTAMP() AS dbt_updated_at
        
    FROM source
    WHERE code IS NOT NULL
)

SELECT * FROM cleaned