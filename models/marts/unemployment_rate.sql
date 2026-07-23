WITH unemployment AS(
    SELECT * , 
    EXTRACT(YEAR FROM CURRENT_DATE) AS current_year,
    LAG(unemployment_rate) OVER(ORDER BY year) AS previous_year_unemployment_rate,
    CASE 
      WHEN year>EXTRACT(YEAR FROM CURRENT_DATE) THEN TRUE 
      ELSE FALSE
    END AS is_forecast 
    FROM {{ref('stg_unemployment')}}
)
SELECT year,unemployment_rate,country,fetched_at,previous_year_unemployment_rate,is_forecast
FROM unemployment
WHERE year<=current_year+1
ORDER BY year DESC



