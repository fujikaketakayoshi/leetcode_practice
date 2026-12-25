class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0
        n = len(s)

        for c in t:
            if i < n and c == s[i]:
                i += 1

        return i == n