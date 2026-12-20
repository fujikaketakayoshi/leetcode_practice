from collections import Counter
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        cnt = Counter(t) - Counter(s)
        return list(cnt.keys())[0]
