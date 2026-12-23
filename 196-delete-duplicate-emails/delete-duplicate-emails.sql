/* Write your T-SQL query statement below */
WITH RankedEmails AS (
    SELECT
        id,
        ROW_NUMBER() OVER (
            PARTITION BY email
            ORDER BY id ASC
        ) AS rn
    FROM Person
)
DELETE FROM RankedEmails
WHERE rn > 1;