/* Write your T-SQL query statement below */
WITH RankedSales AS (
    SELECT
        product_id,
        year,
        quantity,
        price,
        MIN(year) OVER (PARTITION BY product_id) AS first_year
    FROM Sales
)
SELECT
    product_id,
    first_year,
    quantity,
    price
FROM RankedSales
WHERE year = first_year;