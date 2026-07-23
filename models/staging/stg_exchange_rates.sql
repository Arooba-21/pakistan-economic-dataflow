WITH source AS (
    SELECT * FROM {{ source('raw', 'exchange_rates') }}
),
deduplicated AS (
    SELECT DISTINCT ON (date, currency)
        date,
        base_currency,
        currency,
        rate,
        fetched_at
    FROM source
    ORDER BY date, currency, fetched_at DESC
),
cleaned AS (
    SELECT
        date::DATE           AS rate_date,
        base_currency,
        currency,
        rate::NUMERIC(10, 4) AS exchange_rate,
        fetched_at
    FROM deduplicated
)
SELECT * FROM cleaned