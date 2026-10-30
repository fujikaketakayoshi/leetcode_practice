class Solution:
    def wiggleMaxLength(self, nums: list[int]) -> int:
        N = len(nums)

        up = [1] * N
        down = [1] * N

        for i in range(N):
            for j in range(i):
                if nums[i] > nums[j]:
                    up[i] = max(up[i], down[j] + 1)
                elif nums[i] < nums[j]:
                    down[i] = max(down[i], up[j] + 1)

        return max(max(up), max(down))

s = Solution()
print(s.wiggleMaxLength([1, 7, 4, 9, 2, 5]))
print(s.wiggleMaxLength([1, 17, 5, 10, 13, 15, 10, 5, 16, 8]))
print(s.wiggleMaxLength([1, 2, 3, 4, 5, 6, 7, 8, 9]))
