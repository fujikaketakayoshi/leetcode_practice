class Solution:
    def lexicalOrder(self, n: int) -> list[int]:
        ans = []
        i = 1

        for _ in range(n):
            ans.append(i)

            if i * 10 <= n:
                i *= 10
            else:
                while i % 10 == 9 or i + 1 > n:
                    i //= 10

                i += 1

        return ans