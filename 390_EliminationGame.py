class Solution:
    def lastRemaining(self, n: int) -> int:
        arr = list(range(1, n + 1))
        arr.reverse()
        n = len(arr)
        tmp = []
        i = 1
        while len(arr) > 1:
            arr.reverse()
            while i < len(arr):
                tmp.append(arr[i])
                i += 2
            # print(tmp)
            arr = tmp.copy()
            tmp = []
            j = len(arr) - 2
            # print(len(arr), j, len(arr) > 1 and j > -1)
            while len(arr) > 1 and j > -1:
                tmp.append(arr[j])
                j -= 2
            if len(tmp) > 1:
                arr = tmp.copy()
        return arr[0]