class Solution:
    def getMoneyAmount(self, n: int) -> int:
        def dfs(num, l, r, cnt):
            nonlocal ans
            ans = max(ans, cnt)
            if l <= 0 or r <= 0 or l >= n + 1 or r >= n + 1:
                return
            lm = num - (num - l + 1) // 2
            rm = num + (r - num + 1) // 2
            print(num, l, r, lm, rm)
            dfsl = True
            dfsr = True
            if l == num - 1 or l == lm:
                cnt += num
                dfsl = False
            elif lm <= 0:
                dfsl = False
            if num + 1 == r or r == rm:
                cnt += num
                dfsr = False
            elif rm >= n + 1:
                1
                dfsr = False
            
            if dfsl:
                print('dfsl', lm, l, num - 1)
                dfs(lm, l, num - 1, cnt)
            if dfsr:
                print('dfsr', rm, num + 1, r)
                dfs(rm, num + 1, r, cnt)
            return
        ans = 0
        # for g in range(1, n + 1):
        dfs(3, 1, n, 0)
        print(ans)
        # ans = max(ans, cnt)
