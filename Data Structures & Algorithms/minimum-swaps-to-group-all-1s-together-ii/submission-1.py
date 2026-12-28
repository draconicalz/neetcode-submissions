class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        k = sum(nums)
        n = len(nums)
        l = 0
        ones = 0
        best = 0
        for r in range(n + k):
            if r + l + 1 > k:
                ones -= nums[l]
                l += 1
            ones += nums[r % n]
            best = max(ones, best)
        return k - best
