/* Write your T-SQL query statement below */
WITH Categories AS (
    SELECT CAST('Low Salary' AS VARCHAR(20)) AS category
    UNION ALL
    SELECT 'Average Salary'
    UNION ALL
    SELECT 'High Salary'
),
CategorizedAccounts AS (
    SELECT
        CASE
            WHEN income < 20000 THEN 'Low Salary'
            WHEN income BETWEEN 20000 AND 50000 THEN 'Average Salary'
            ELSE 'High Salary'
        END AS category
    FROM Accounts
)
SELECT
    c.category,
    COUNT(a.category) AS accounts_count
FROM Categories AS c
LEFT JOIN CategorizedAccounts AS a
    ON c.category = a.category
GROUP BY c.category;