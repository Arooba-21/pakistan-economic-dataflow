WITH source AS (
    SELECT * FROM {{ source('raw', 'exports') }}
),
deduplicated AS (
    SELECT DISTINCT ON (year)
        year,
        export_usd,
        country,
        fetched_at
    FROM source
    ORDER BY year,fetched_at DESC
),
cleaned AS (
    SELECT
        year::INTEGER        AS year,
        export_usd::NUMERIC   AS export_usd,
        fetched_at,
        country
    FROM deduplicated
)
SELECT * FROM cleaned