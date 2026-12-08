class Solution:
    def lexicalOrder(self, n: int) -> list[int]:
        ns = list(map(str, range(1, n + 1)))
        ns.sort()
        return list(map(int, ns))

s = Solution()
print(s.lexicalOrder(13))
