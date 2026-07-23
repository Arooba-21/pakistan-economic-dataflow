WITH source AS (
    SELECT * FROM {{ source('raw', 'fuel_prices') }}
),

deduplicated AS (
    SELECT DISTINCT ON (date, product_name)
        date,
        effective_date,
        product_name,
        price_pkr_per_litre,
        source,
        fetched_at
    FROM source
    ORDER BY date, product_name, fetched_at DESC
),

cleaned AS (
    SELECT
        date::DATE                          AS price_date,
        effective_date,
        TRIM(product_name)                  AS product_name,
        price_pkr_per_litre::NUMERIC(10,2)  AS price_pkr_per_litre,
        source,
        fetched_at
    FROM deduplicated
)

SELECT * FROM cleaned