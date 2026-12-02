class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            ra = find(a)
            rb = find(b)

            if ra != rb:
                parent[ra] = rb

        # Connect indices
        for a, b in pairs:
            union(a, b)

        # Group characters by their component
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        # Sort characters in each group
        for root in groups:
            groups[root].sort(reverse=True)

        # Build the smallest string
        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return ''.join(result)