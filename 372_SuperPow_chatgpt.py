class Solution:
    def superPow(self, a: int, b: list[int]) -> int:
        mod = 1337
        a %= mod
        ans = 1

        for digit in b:
            ans = (
                pow(ans, 10, mod) * pow(a, digit, mod)
            ) % mod

        return ans

s = Solution()
print(s.superPow(2, [3]))
print(s.superPow(2, [3, 4, 5, 6, 7, 8, 9]))