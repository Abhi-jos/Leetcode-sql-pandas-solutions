class Solution:
    def minimumPushes(self, word: str) -> int:
        n = len(word)
        full_groups, rem = divmod(n, 8)
        return 8 * full_groups * (full_groups + 1) // 2 + rem * (full_groups + 1)