class Solution:
    def lexicalOrder(self, n: int) -> list[int]:
        ans = []
        def dfs(i, n):
            if i <= n:
                ans.append(i)
            else:
                return
            for d in range(0, 10):
                dfs(int(str(i) + str(d)), n)

        for j in range(1, 10):
            dfs(j, n)
        return ans