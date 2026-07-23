WITH gdp AS(
    SELECT * , 
    EXTRACT(YEAR FROM CURRENT_DATE) AS current_year,
    LAG(gdp_growth_rate) OVER(ORDER BY year) AS previous_year_gdp,
    CASE 
      WHEN year>EXTRACT(YEAR FROM CURRENT_DATE) THEN TRUE 
      ELSE FALSE
    END AS is_forecast 
    FROM {{ref('stg_gdp_growth')}}
)
SELECT year,gdp_growth_rate,country,fetched_at,previous_year_gdp,is_forecast
FROM gdp
WHERE year<=current_year+1
ORDER BY year DESC
   


