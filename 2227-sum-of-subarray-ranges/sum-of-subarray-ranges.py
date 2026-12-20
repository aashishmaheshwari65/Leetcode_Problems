class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        n = len(nums)

        for i in range(n):
            mn = mx = nums[i]

            for j in range(i + 1, n):
                mn = min(mn, nums[j])
                mx = max(mx, nums[j])

                ans += mx - mn

        return ans