/* Write your T-SQL query statement below */
WITH BoardedQueue AS (
    SELECT
        person_name,
        turn,
        SUM(weight) OVER (ORDER BY turn) AS total_weight
    FROM Queue
)
SELECT TOP (1) person_name
FROM BoardedQueue
WHERE total_weight <= 1000
ORDER BY turn DESC;