class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        tmp = []
        for row in matrix:
            for r in row:
                tmp.append(r)
        tmp.sort()
        return tmp[k - 1]

s = Solution()
matrix = [[1,5,9],[10,11,13],[12,13,15]]
k = 8
print(s.kthSmallest(matrix, k))
