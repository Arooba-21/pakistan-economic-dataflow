WITH source AS (
    SELECT * FROM {{ source('raw', 'government_debt') }}
),
deduplicated AS (
    SELECT DISTINCT ON (year)
        year,
        government_debt_rate,
        country,
        fetched_at
    FROM source
    ORDER BY year,fetched_at DESC
),
cleaned AS (
    SELECT
        year::INTEGER        AS year,
        government_debt_rate::NUMERIC(10,2)   AS government_debt_rate,
        fetched_at,
        country
    FROM deduplicated
)
SELECT * FROM cleaned