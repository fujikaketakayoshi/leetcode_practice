import random
class Solution:
    def __init__(self, nums: list[int]):
        self.orig = nums.copy()
        self.arr = nums.copy()

    def reset(self) -> list[int]:
        return self.orig

    def shuffle(self) -> list[int]:
        setidx = set(range(len(self.arr)))
        tmp = []
        for _ in range(len(self.arr)):
            r = random.randrange(len(self.arr))
            while r not in setidx:
                r = random.randrange(len(self.arr))
            setidx.remove(r)
            tmp.append(self.arr[r])
        return tmp



# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.reset()
# param_2 = obj.shuffle()