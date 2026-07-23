WITH gdr AS(
    SELECT * , 
    EXTRACT(YEAR FROM CURRENT_DATE) AS current_year,
    LAG(government_debt_rate) OVER(ORDER BY year) AS previous_year_government_debt,
    CASE 
      WHEN year>EXTRACT(YEAR FROM CURRENT_DATE) THEN TRUE 
      ELSE FALSE
    END AS is_forecast 
    FROM {{ref('stg_government_debt')}}
)
SELECT year,government_debt_rate,country,fetched_at,previous_year_government_debt,is_forecast
FROM gdr
WHERE year<=current_year+1
ORDER BY year DESC



