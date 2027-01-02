from collections import Counter
class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        ans = 0
        def dfs(t):
            nonlocal ans
            cnt = Counter(t)
            less = set()
            for c, v in cnt.items():
                if v < k:
                    less.add(c)
            # print(less)
            q = [t]
            for c in less:
                tmp = []
                while q:
                    st = q.pop()
                    for nst in st.split(c):
                        if len(nst) >= k:
                            tmp.append(nst)
                q = tmp.copy()
            print(t, q)
            if len(q) == 1 and q[0] == t:
                ans = max(ans, len(t))
                return
            for qs in q:
                dfs(qs)
        
        dfs(s)
        return ans