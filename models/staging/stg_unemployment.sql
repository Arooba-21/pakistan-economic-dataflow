WITH source AS (
    SELECT * FROM {{ source('raw', 'unemployment') }}
),
deduplicated AS (
    SELECT DISTINCT ON (year)
        year,
        unemployment_rate,
        country,
        fetched_at
    FROM source
    ORDER BY year,fetched_at DESC
),
cleaned AS (
    SELECT
        year::INTEGER        AS year,
        unemployment_rate::NUMERIC(10,2)   AS unemployment_rate,
        fetched_at,
        country
    FROM deduplicated
)
SELECT * FROM cleaned