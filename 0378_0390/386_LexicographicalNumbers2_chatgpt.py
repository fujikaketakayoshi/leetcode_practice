class Solution:
    def lexicalOrder(self, n: int) -> list[int]:
        ans = []
        def dfs(i):
            if i > n:
                return
            ans.append(i)
            for d in range(10):
                dfs(i * 10 + d)

        for j in range(1, 10):
            dfs(j)
        return ans