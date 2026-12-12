class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        M = 100000

        # Three largest and two smallest values
        hi1 = hi2 = hi3 = float('-inf')
        lo1 = lo2 = float('inf')

        # Two largest absolute values
        a1 = a2 = 0

        for x in nums:
            if x >= hi1:
                hi3, hi2, hi1 = hi2, hi1, x
            elif x >= hi2:
                hi3, hi2 = hi2, x
            elif x > hi3:
                hi3 = x

            if x <= lo1:
                lo2, lo1 = lo1, x
            elif x < lo2:
                lo2 = x

            v = abs(x)
            if v >= a1:
                a2, a1 = a1, v
            elif v > a2:
                a2 = v

        # Replace one of the selected three elements
        ans = a1 * a2 * M

        # Replace an element outside the selected three
        if len(nums) >= 4:
            ans = max(
                ans,
                hi1 * hi2 * hi3,
                hi1 * lo1 * lo2
            )

        return ans