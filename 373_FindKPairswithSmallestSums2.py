import heapq
class Solution:
    def kSmallestPairs(self, nums1: list[int], nums2: list[int], k: int) -> list[list[int]]:
        hq = []
        for n1 in nums1:
            if len(hq) == k and hq[0][0] >= -(n1 + nums2[0]):
                break
            for n2 in nums2:
                if len(hq) < k:
                    heapq.heappush(hq, (-(n1 + n2), n1, n2))
                elif hq[0][0] < -(n1 + n2):
                    heapq.heappop(hq)
                    heapq.heappush(hq, (-(n1 + n2), n1, n2))
                else:
                    break
        # print(hq)
        ans = []
        for s, n1, n2 in hq:
            ans.append((n1, n2))
        ans.sort()
        return ans