{{
    config(
        materialized='ephemeral'
    )
}}

WITH encounters AS (
    SELECT * FROM {{ ref('stg_encounters') }}
),

patients AS (
    SELECT * FROM {{ ref('stg_patients') }}
),

-- Calculate 30-day readmissions
encounter_sequence AS (
    SELECT
        e.*,
        p.age_years AS patient_age,
        p.gender AS patient_gender,
        p.marital_status,
        p.race,
        
        LAG(e.encounter_end_timestamp) OVER (
            PARTITION BY e.patient_id 
            ORDER BY e.encounter_start_timestamp
        ) AS previous_encounter_end,
        
        DATEDIFF(
            'day',
            LAG(e.encounter_end_timestamp) OVER (
                PARTITION BY e.patient_id 
                ORDER BY e.encounter_start_timestamp
            ),
            e.encounter_start_timestamp
        ) AS days_since_last_encounter
        
    FROM encounters e
    LEFT JOIN patients p ON e.patient_id = p.patient_id
    WHERE e.is_ongoing = FALSE
),

final AS (
    SELECT
        *,
        
        -- 30-day readmission logic
        CASE 
            WHEN days_since_last_encounter IS NOT NULL
                AND days_since_last_encounter <= 30 
                AND days_since_last_encounter > 0
            THEN TRUE 
            ELSE FALSE 
        END AS is_30day_readmission,
        
        -- Flags
        CASE WHEN length_of_stay_days >= 7 THEN TRUE ELSE FALSE END AS is_extended_stay,
        CASE WHEN total_cost > 10000 THEN TRUE ELSE FALSE END AS is_high_cost,
        

        
    FROM encounter_sequence
)

SELECT * FROM final