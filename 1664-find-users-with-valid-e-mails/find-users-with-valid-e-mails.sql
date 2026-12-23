/* Write your T-SQL query statement below */
SELECT
    user_id,
    name,
    mail
FROM Users
WHERE mail LIKE '%@leetcode.com' COLLATE Latin1_General_CS_AS
  AND LEFT(mail, LEN(mail) - LEN('@leetcode.com')) LIKE '[A-Za-z]%' COLLATE Latin1_General_CS_AS
  AND PATINDEX('%[^A-Za-z0-9_.-]%', LEFT(mail, LEN(mail) - LEN('@leetcode.com'))) = 0;