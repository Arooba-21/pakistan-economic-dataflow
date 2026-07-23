WITH source AS (
    SELECT * FROM {{ source('raw', 'inflation') }}
),
deduplicated AS (
    SELECT DISTINCT ON (year)
        year,
        inflation_rate,
        country,
        fetched_at
    FROM source
    ORDER BY year,fetched_at DESC
),
cleaned AS (
    SELECT
        year::INTEGER        AS year,
        inflation_rate::NUMERIC(10,2)   AS inflation_rate,
        fetched_at,
        country
    FROM deduplicated
)
SELECT * FROM cleaned