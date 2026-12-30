class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res: list[str] = []
        path: list[str] = []

        def backtrack(open_used: int, close_used: int) -> None:
            if len(path) == 2 * n:
                res.append("".join(path))
                return

            if open_used < n:
                path.append("(")
                backtrack(open_used + 1, close_used)
                path.pop()

            if close_used < open_used:
                path.append(")")
                backtrack(open_used, close_used + 1)
                path.pop()

        backtrack(0, 0)
        return res