class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        prev = [-1] * 26
        ans = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')

            ans += (i - prev[idx]) * (n - i)
            prev[idx] = i

        return ans