WITH source AS (
    SELECT * FROM {{ source('raw', 'gold_prices') }}
),
deduplicated AS (
    SELECT DISTINCT ON (date, metal, currency)
        date,
        metal,
        currency,
        price_usd,
        open_price,
        high_price,
        low_price,
        fetched_at
    FROM source
    ORDER BY date, metal, currency, fetched_at DESC
),
cleaned AS (
    SELECT
        date::DATE              AS price_date,
        metal,
        currency,
        price_usd::NUMERIC(10,2)   AS price_usd,
        open_price::NUMERIC(10,2)  AS open_price,
        high_price::NUMERIC(10,2)  AS high_price,
        low_price::NUMERIC(10,2)   AS low_price,
        -- Daily price change
        ROUND(price_usd::NUMERIC - open_price::NUMERIC, 2) AS daily_change,
        -- Daily range (high - low)
        ROUND(high_price::NUMERIC - low_price::NUMERIC, 2) AS daily_range,
        fetched_at
    FROM deduplicated
)
SELECT * FROM cleaned