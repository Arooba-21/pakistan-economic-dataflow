{{ config(schema='marts', materialized='table') }}

WITH gold AS (
    SELECT * FROM {{ ref('stg_gold_prices') }}
),

-- PKR rate nikalo exchange rates se
pkr_rate AS (
    SELECT
        rate_date,
        exchange_rate AS usd_to_pkr
    FROM {{ ref('stg_exchange_rates') }}
    WHERE currency = 'PKR'
),

-- Join karo dono tables
final AS (
    SELECT
        g.price_date,
        g.metal,
        g.price_usd,
        g.open_price,
        g.high_price,
        g.low_price,
        g.daily_change,
        g.daily_range,
        p.usd_to_pkr,

        -- Gold price PKR mein convert karo
        ROUND(g.price_usd * p.usd_to_pkr, 2)      AS price_pkr,
        ROUND(g.open_price * p.usd_to_pkr, 2)      AS open_pkr,
        ROUND(g.daily_change * p.usd_to_pkr, 2)    AS daily_change_pkr,

        -- Price change percentage
        ROUND(
            (g.daily_change / NULLIF(g.open_price, 0)) * 100
        , 2)                                         AS change_pct,

        g.fetched_at
    FROM gold g
    LEFT JOIN pkr_rate p ON g.price_date = p.rate_date
)

SELECT * FROM final
ORDER BY price_date DESC