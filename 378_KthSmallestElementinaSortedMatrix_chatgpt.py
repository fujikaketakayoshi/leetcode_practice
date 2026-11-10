from bisect import bisect_right

class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        n = len(matrix)
        l = matrix[0][0]
        r = matrix[-1][-1]

        while l < r:
            mid = (l + r) // 2

            cnt = 0
            for row in matrix:
                cnt += bisect_right(row, mid)

            if cnt < k:
                l = mid + 1
            else:
                r = mid

        return l