WITH source AS (
    SELECT * FROM {{ source('raw', 'imports') }}
),
deduplicated AS (
    SELECT DISTINCT ON (year)
        year,
        import_usd,
        country,
        fetched_at
    FROM source
    ORDER BY year,fetched_at DESC
),
cleaned AS (
    SELECT
        year::INTEGER        AS year,
        import_usd::NUMERIC   AS import_usd,
        fetched_at,
        country
    FROM deduplicated
)
SELECT * FROM cleaned