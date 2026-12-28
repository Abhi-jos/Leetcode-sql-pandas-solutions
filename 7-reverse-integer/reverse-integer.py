class Solution:
    def reverse(self, x: int) -> int:
        if x == 0:
            return 0

        is_neg = x < 0
        bound = "2147483648" if is_neg else "2147483647"

        rev_s = str(abs(x))[::-1].lstrip("0")
        if not rev_s:
            return 0

        if len(rev_s) > len(bound) or (len(rev_s) == len(bound) and rev_s > bound):
            return 0

        val = int(rev_s)
        return -val if is_neg else val