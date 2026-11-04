class Solution:
    def superPow(self, a: int, b: list[int]) -> int:
        ans = 0
        for i, bb in enumerate(reversed(b)):
            if bb == 0:
                continue
            ans += a ** (10 ** i * bb) % 1337
        return ans