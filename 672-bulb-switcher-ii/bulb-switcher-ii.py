class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        patterns = set()

        for mask in range(16):
            bits = bin(mask).count('1')

            if bits <= presses and (presses - bits) % 2 == 0:
                state = []

                for i in range(1, min(n, 6) + 1):
                    on = 1

                    if mask & 1:
                        on ^= 1
                    if mask & 2 and i % 2 == 0:
                        on ^= 1
                    if mask & 4 and i % 2 == 1:
                        on ^= 1
                    if mask & 8 and i % 3 == 1:
                        on ^= 1

                    state.append(on)

                patterns.add(tuple(state))

        return len(patterns)