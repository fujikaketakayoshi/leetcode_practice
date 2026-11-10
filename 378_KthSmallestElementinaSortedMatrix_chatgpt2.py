from bisect import bisect_right

class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        n = len(matrix)
        l = matrix[0][0]
        r = matrix[-1][-1]

        def count_leq(matrix, mid):
            n = len(matrix)
            y, x = 0, n - 1
            cnt = 0

            while y < n and x >= 0:
                if matrix[y][x] <= mid:
                    cnt += x + 1
                    y += 1
                else:
                    x -= 1

            return cnt
        
        while l < r:
            mid = (l + r) // 2
            cnt = 0
            cnt += count_leq(matrix, mid)
            if cnt < k:
                l = mid + 1
            else:
                r = mid

        return l