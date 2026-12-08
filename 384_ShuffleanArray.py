import random
class Solution:
    def __init__(self, nums: list[int]):
        self.orig = nums.copy()
        self.arr = nums.copy()

    def reset(self) -> list[int]:
        return self.orig

    def shuffle(self) -> list[int]:
        tmp = self.arr.copy()
        ans = []
        for _ in range(len(self.arr)):
            idx = random.randrange(len(tmp))
            v = tmp[idx]
            tmp[idx] = tmp[-1]
            tmp.pop()
            ans.append(v)
        return ans



# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.reset()
# param_2 = obj.shuffle()