from functools import lru_cache


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)

        @lru_cache(None)
        def dp(i: int, j: int) -> bool:
            if j == n:
                return i == m

            first_match = i < m and (p[j] == s[i] or p[j] == ".")

            if j + 1 < n and p[j + 1] == "*":
                return dp(i, j + 2) or (first_match and dp(i + 1, j))

            return first_match and dp(i + 1, j + 1)

        return dp(0, 0)