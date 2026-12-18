
from collections import deque
from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        # Prefix sums
        P = [0] * (n + 1)
        C = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        INF = float('inf')

        # prev[j] = minimum cost to divide first j elements
        # into the previous number of subarrays
        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for groups in range(1, n + 1):
            curr = [INF] * (n + 1)
            hull = deque()

            for r in range(groups - 1, n):

                # Add a line for a possible starting position
                b = prev[r]

                if b != INF:
                    m = -C[r]

                    while len(hull) >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]

                        if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                            hull.pop()
                        else:
                            break

                    hull.append((m, b))

                x = P[r + 1] + k * groups

                # Find the minimum line value
                while len(hull) >= 2:
                    m1, b1 = hull[0]
                    m2, b2 = hull[1]

                    if m1 * x + b1 >= m2 * x + b2:
                        hull.popleft()
                    else:
                        break

                if hull:
                    m, b = hull[0]
                    curr[r + 1] = x * C[r + 1] + m * x + b

            ans = min(ans, curr[n])
            prev = curr

        return ans
