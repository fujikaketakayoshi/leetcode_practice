from collections import defaultdict

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        cnt = defaultdict(int)

        for c in magazine:
            cnt[c] += 1

        for c in ransomNote:
            cnt[c] -= 1
            if cnt[c] < 0:
                return False

        return True