WITH source AS (
    SELECT * FROM {{ source('raw', 'gdp_growth') }}
),
deduplicated AS (
    SELECT DISTINCT ON (year)
        year,
        gdp_growth_rate,
        country,
        fetched_at
    FROM source
    ORDER BY year,fetched_at DESC
),
cleaned AS (
    SELECT
        year::INTEGER        AS year,
        gdp_growth_rate::NUMERIC(10,2)   AS gdp_growth_rate,
        fetched_at,
        country
    FROM deduplicated
)
SELECT * FROM cleaned