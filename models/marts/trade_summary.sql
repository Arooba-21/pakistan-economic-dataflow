WITH yearly_rate AS (
    SELECT 
        EXTRACT(YEAR FROM rate_date) AS year,
        AVG(exchange_rate) AS avg_usd_rate
    FROM {{ ref('exchange_summary') }}
    WHERE currency = 'PKR'
    GROUP BY EXTRACT(YEAR FROM rate_date)
),
combined AS (
    SELECT
        e.year,
        e.export_usd,
        i.import_usd,
        i.country,
        yr.avg_usd_rate
    FROM {{ ref('stg_exports') }} e
    JOIN {{ ref('stg_imports') }} i ON e.year = i.year
    LEFT JOIN yearly_rate yr ON e.year = yr.year
)
SELECT
    year,
    export_usd,
    import_usd,
    country,
    ROUND(export_usd * avg_usd_rate,2) AS export_pkr,
    ROUND(import_usd * avg_usd_rate,2) AS import_pkr,
    (export_usd - import_usd) AS trade_balance_usd,
    ROUND((export_usd - import_usd) * avg_usd_rate,2) AS trade_balance_pkr
FROM combined
ORDER BY year DESC