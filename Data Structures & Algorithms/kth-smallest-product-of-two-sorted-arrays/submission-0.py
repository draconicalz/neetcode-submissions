import math
from bisect import bisect_left, bisect_right
class Solution:
    def kthSmallestProduct(self, nums1: List[int], nums2: List[int], k: int) -> int:
        nums2.sort()
        def countLe(val):
            count = 0
            for x in nums1:
                if x > 0:
                    count += bisect_right(nums2, val / x)
                elif x < 0:
                    target = math.ceil(val / x)
                    count += len(nums2) - bisect_left(nums2, target)
                else:
                    if val >= 0:
                        count += len(nums2)
            return count

        l, h = -10**10 - 1, 10**10 + 1

        res = h

        while l < h:
            mid = (l + h) // 2
            if countLe(mid) >= k:
                res = mid
                h = mid
            else:
                l = mid + 1
        return res
