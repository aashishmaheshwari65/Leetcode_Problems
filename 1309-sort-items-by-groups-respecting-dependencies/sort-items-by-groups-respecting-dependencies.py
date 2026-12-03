from collections import deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:

        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs and indegree arrays
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sort helper
        def topo_sort(graph, indegree):
            q = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)

            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return order if len(order) == len(indegree) else []

        # Sort all items
        item_order = topo_sort(item_graph, item_indegree)

        if not item_order:
            return []

        # Sort all groups
        group_order = topo_sort(group_graph, group_indegree)

        if not group_order:
            return []

        # Collect sorted items by group
        group_items = [[] for _ in range(m)]

        for item in item_order:
            group_items[group[item]].append(item)

        # Build final result following group order
        result = []

        for g in group_order:
            result.extend(group_items[g])

        return result