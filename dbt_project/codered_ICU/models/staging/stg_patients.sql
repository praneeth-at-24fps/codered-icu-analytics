{{
    config(
        materialized='view'
    )
}}

WITH source AS (
    SELECT * FROM {{ source('bronze', 'patients_clean') }}
),

cleaned AS (
    SELECT
        -- Primary Key
        id AS patient_id,
        
        -- Demographics
        UPPER(TRIM(gender)) AS gender,
        birthdate AS birth_date,
        deathdate AS death_date,
        
        -- Calculate age
        CASE 
            WHEN deathdate IS NOT NULL 
            THEN DATEDIFF('year', birthdate, deathdate)
            ELSE DATEDIFF('year', birthdate, CURRENT_DATE())
        END AS age_years,
        
        -- Status
        CASE WHEN deathdate IS NULL THEN TRUE ELSE FALSE END AS is_alive,
        
        -- Personal info
        TRIM(prefix) AS name_prefix,
        TRIM(middle) AS middle_name,
        TRIM(suffix) AS name_suffix,
        TRIM(maiden) AS maiden_name,
        UPPER(TRIM(marital)) AS marital_status,
        TRIM(race) AS race,
        TRIM(ethnicity) AS ethnicity,
        
        -- Location
        TRIM(birthplace) AS birthplace,
        TRIM(county) AS county,
        fips AS fips_code,
        lat AS latitude,
        lon AS longitude,
        
        -- Financial
        COALESCE(healthcare_expenses, 0) AS total_expenses,
        COALESCE(healthcare_coverage, 0) AS total_coverage,
        COALESCE(income, 0) AS annual_income,
        
        -- Identifiers
        ssn,
        drivers AS drivers_license,
        passport AS passport_number,
        
        -- Metadata
        CURRENT_TIMESTAMP() AS dbt_updated_at
        
    FROM source
    WHERE id IS NOT NULL
)

SELECT * FROM cleaned