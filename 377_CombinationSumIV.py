class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        tmp = []
        ans = 0

        def dfs(total):
            nonlocal ans
            if total == target:
                ans += 1
                return
            elif total > target:
                return
            for n in nums:
                tmp.append(n)
                dfs(total + n)
                tmp.pop()
        
        dfs(0)
        return ans
