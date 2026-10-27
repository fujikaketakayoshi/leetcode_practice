from functools import cache

class Solution:
    def getMoneyAmount(self, n: int) -> int:

        @cache
        def dfs(l, r):
            if l >= r:
                return 0

            ans = float('inf')

            for x in range(l, r + 1):
                left = dfs(l, x - 1)
                right = dfs(x + 1, r)

                cost = x + max(left, right)
                ans = min(ans, cost)

            return ans

        return dfs(1, n)

s = Solution()
print(s.getMoneyAmount(10))
print(s.getMoneyAmount(100))