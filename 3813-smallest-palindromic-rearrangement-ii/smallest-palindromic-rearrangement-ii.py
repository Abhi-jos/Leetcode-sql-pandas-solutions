from collections import Counter
from functools import lru_cache
import math


class Solution:
    def smallestPalindrome(self, s: str, k: int) -> str:
        freq = Counter(s)
        mid = ""
        half_counts: dict[str, int] = {}

        odd_count = 0
        for ch in sorted(freq):
            cnt = freq[ch]
            if cnt % 2 == 1:
                odd_count += 1
                mid = ch
            if cnt // 2 > 0:
                half_counts[ch] = cnt // 2

        if odd_count > 1:
            return ""

        chars = sorted(half_counts.keys())
        idx_map = {ch: i for i, ch in enumerate(chars)}
        init_counts = tuple(half_counts[ch] for ch in chars)
        half_len = sum(init_counts)

        @lru_cache(None)
        def count_ways(counts: tuple[int, ...], cap: int) -> int:
            rem = sum(counts)
            if rem == 0:
                return 1
            ways = 1
            for c in counts:
                if c == 0:
                    continue
                ways *= math.comb(rem, c)
                if ways >= cap:
                    return cap
                rem -= c
            return ways

        if count_ways(init_counts, k) < k:
            return ""

        cur_counts = list(init_counts)
        rem_k = k
        half_chars: list[str] = []

        for _ in range(half_len):
            placed = False
            for i, ch in enumerate(chars):
                if cur_counts[i] == 0:
                    continue
                cur_counts[i] -= 1
                ways = count_ways(tuple(cur_counts), rem_k)
                if ways >= rem_k:
                    half_chars.append(ch)
                    placed = True
                    break
                rem_k -= ways
                cur_counts[i] += 1
            if not placed:
                return ""

        half_str = "".join(half_chars)
        return half_str + mid + half_str[::-1]