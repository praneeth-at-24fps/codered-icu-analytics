{{
    config(
        materialized='table',
        schema='gold'
    )
}}

WITH conditions AS (
    SELECT DISTINCT
        condition_system,
        condition_code,
        condition_description
    FROM {{ ref('stg_conditions') }}
),

final AS (
    SELECT
        -- Surrogate Key
        {{ dbt_utils.generate_surrogate_key(['condition_code']) }} AS condition_key,
        
        -- Natural Key
        condition_system,
        condition_code,
        condition_description,
        
        -- Categorization
        CASE 
            WHEN LOWER(condition_description) LIKE '%diabetes%' THEN 'Diabetes'
            WHEN LOWER(condition_description) LIKE '%hypertension%' THEN 'Hypertension'
            WHEN LOWER(condition_description) LIKE '%heart%' OR LOWER(condition_description) LIKE '%cardiac%' THEN 'Cardiac'
            WHEN LOWER(condition_description) LIKE '%cancer%' OR LOWER(condition_description) LIKE '%malignant%' THEN 'Cancer'
            WHEN LOWER(condition_description) LIKE '%asthma%' OR LOWER(condition_description) LIKE '%copd%' THEN 'Respiratory'
            WHEN LOWER(condition_description) LIKE '%fracture%' OR LOWER(condition_description) LIKE '%injury%' THEN 'Injury'
            ELSE 'Other'
        END AS condition_category,
        
        -- Metadata
        CURRENT_TIMESTAMP() AS record_created_at
        
    FROM conditions
)

SELECT * FROM final