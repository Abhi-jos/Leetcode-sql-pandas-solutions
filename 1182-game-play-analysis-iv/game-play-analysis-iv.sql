/* Write your T-SQL query statement below */
WITH FirstLogin AS (
    SELECT
        player_id,
        MIN(event_date) AS first_date
    FROM Activity
    GROUP BY player_id
),
NextDayLogin AS (
    SELECT DISTINCT
        a.player_id
    FROM Activity AS a
    INNER JOIN FirstLogin AS f
        ON a.player_id = f.player_id
       AND a.event_date = DATEADD(DAY, 1, f.first_date)
)
SELECT
    CAST(
        ROUND(
            COUNT(n.player_id) * 1.0 / NULLIF(COUNT(f.player_id), 0),
            2
        ) AS DECIMAL(5, 2)
    ) AS fraction
FROM FirstLogin AS f
LEFT JOIN NextDayLogin AS n
    ON f.player_id = n.player_id;