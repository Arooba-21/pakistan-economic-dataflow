WITH exchange_rates AS (
    SELECT * FROM {{ ref('stg_exchange_rates') }}
),
pkr_rates AS (
    SELECT
        rate_date,
        currency,
        exchange_rate,
        -- PKR rate (USD to PKR)
        MAX(CASE WHEN currency = 'PKR' 
            THEN exchange_rate END) 
            OVER (PARTITION BY rate_date) AS usd_to_pkr
    FROM exchange_rates
),
final AS (
    SELECT
        p.rate_date,
        p.currency,
        p.exchange_rate, 
        p.usd_to_pkr,
        -- Har currency ki PKR mein value
        ROUND(p.usd_to_pkr / p.exchange_rate, 2) AS pkr_per_unit,
        -- Kitne PKR mein 1 unit milti hai
        e.fetched_at     
    FROM pkr_rates p
    JOIN exchange_rates e USING (rate_date, currency)
)
SELECT * FROM final
ORDER BY rate_date DESC, currency
