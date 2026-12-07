class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = [False] * n
        count = 0

        for i in range(n):
            if hamsters[i] == 'H':

                # Already fed by the left bucket
                if i > 0 and buckets[i - 1]:
                    continue

                # Place bucket on the right
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets[i + 1] = True

                # Otherwise, place bucket on the left
                elif i > 0 and hamsters[i - 1] == '.':
                    buckets[i - 1] = True

                # No available position
                else:
                    return -1

                count += 1

        return count