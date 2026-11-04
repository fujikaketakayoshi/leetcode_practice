from functools import cache
class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        @cache
        def dfs(total):
            if total == target:
                return 1
            elif total > target:
                return 0
            
            ans = 0
            for n in nums:
                ans += dfs(total + n)

            return ans
        return dfs(0)