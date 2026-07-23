WITH inflation AS(
    SELECT * , 
    EXTRACT(YEAR FROM CURRENT_DATE) AS current_year,
    LAG(inflation_rate) OVER(ORDER BY year) AS previous_year_inflation,
    CASE 
      WHEN year>EXTRACT(YEAR FROM CURRENT_DATE) THEN TRUE 
      ELSE FALSE
    END AS is_forecast 
    FROM {{ref('stg_inflation')}}
)
SELECT year,inflation_rate,country,fetched_at,previous_year_inflation,is_forecast
FROM inflation
WHERE year<=current_year+1
ORDER BY year DESC
   


