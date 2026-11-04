import heapq

class Solution:
    def kSmallestPairs(
        self, nums1: list[int], nums2: list[int], k: int
    ) -> list[list[int]]:
        hq = [
            (nums1[i] + nums2[0], i, 0)
            for i in range(min(len(nums1), k))
        ]
        heapq.heapify(hq)

        ans = []

        while hq and len(ans) < k:
            s, i, j = heapq.heappop(hq)
            ans.append([nums1[i], nums2[j]])
            # 取り出した行の、次の組を候補にする
            if j + 1 < len(nums2):
                heapq.heappush(
                    hq,
                    (nums1[i] + nums2[j + 1], i, j + 1)
                )

        return ans