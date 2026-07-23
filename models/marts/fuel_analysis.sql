{{ config(schema='marts', materialized='table') }}

WITH fuel AS (
    SELECT * FROM {{ ref('stg_fuel_prices') }}
),
pkr_rate AS (
    SELECT
        rate_date,
        exchange_rate AS usd_to_pkr
    FROM {{ ref('stg_exchange_rates') }}
    WHERE currency = 'PKR'
),
final AS (
    SELECT
        f.price_date,
        f.effective_date,
        f.product_name,
        f.price_pkr_per_litre,

        -- USD mein price nikalo (international comparison ke liye)
        ROUND(
            f.price_pkr_per_litre / NULLIF(p.usd_to_pkr, 0)
        , 4)                            AS price_usd_per_litre,

        -- Kitne litres $1 mein aate hain
        ROUND(
            p.usd_to_pkr / NULLIF(f.price_pkr_per_litre, 0)
        , 2)                            AS litres_per_usd,

        p.usd_to_pkr,
        f.source,
        f.fetched_at
    FROM fuel f
    LEFT JOIN pkr_rate p ON f.price_date = p.rate_date
)
SELECT * FROM final
ORDER BY price_date DESC, product_name