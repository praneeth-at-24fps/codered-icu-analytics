{{
    config(
        materialized='table',
        schema='gold'
    )
}}

WITH patients AS (
    SELECT * FROM {{ ref('stg_patients') }}
),

final AS (
    SELECT
        -- Surrogate Key
        {{ dbt_utils.generate_surrogate_key(['patient_id']) }} AS patient_key,
        
        -- Natural Key
        patient_id,
        
        -- Demographics
        gender,
        age_years,
        birth_date,
        death_date,
        is_alive,
        marital_status,
        race,
        ethnicity,
        
        -- Age Band
        CASE 
            WHEN age_years < 18 THEN '0-17 (Minor)'
            WHEN age_years < 30 THEN '18-29 (Young Adult)'
            WHEN age_years < 50 THEN '30-49 (Adult)'
            WHEN age_years < 65 THEN '50-64 (Middle Age)'
            ELSE '65+ (Senior)'
        END AS age_band,
        
        -- Generation
        CASE 
            WHEN YEAR(birth_date) <= 1945 THEN 'Silent Generation'
            WHEN YEAR(birth_date) <= 1964 THEN 'Baby Boomer'
            WHEN YEAR(birth_date) <= 1980 THEN 'Generation X'
            WHEN YEAR(birth_date) <= 1996 THEN 'Millennial'
            ELSE 'Generation Z'
        END AS generation,
        
        -- Location
        birthplace,
        county,
        fips_code,
        latitude,
        longitude,
        
        -- Financial
        total_expenses,
        total_coverage,
        annual_income,
        
        -- Identifiers
        ssn,
        drivers_license,
        passport_number,
        
        -- Metadata
        dbt_updated_at,
        CURRENT_TIMESTAMP() AS record_created_at
        
    FROM patients
)

SELECT * FROM final