from collections import defaultdict
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        cntm = defaultdict(int)
        for c in magazine:
            cntm[c] += 1
        
        cntr = defaultdict(int)
        for c in ransomNote:
            cntr[c] += 1
            if cntr[c] > cntm[c]:
                return False
        return True
