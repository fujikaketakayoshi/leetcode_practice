from collections import Counter

class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        def dfs(t):
            if len(t) < k:
                return 0

            cnt = Counter(t)

            for c, v in cnt.items():
                if v < k:
                    best = 0
                    for st in t.split(c):
                        result = dfs(st)
                        best = max(best, result)
                    return best

            # すべての文字がk回以上登場する
            return len(t)

        return dfs(s)