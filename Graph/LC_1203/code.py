from collections import deque


class Solution:
    def sortItems(self, n: int, m: int, group: list[int],
                  beforeItems: list[list[int]]) -> list[int]:
        groups = group.copy()
        for item in range(n):
            if groups[item] == -1:
                groups[item] = m
                m += 1

        item_edges = [[] for _ in range(n)]
        group_edges = [set() for _ in range(m)]
        item_indegree = [0] * n
        group_indegree = [0] * m

        for item, prerequisites in enumerate(beforeItems):
            target_group = groups[item]
            for prerequisite in prerequisites:
                source_group = groups[prerequisite]
                if source_group == target_group:
                    item_edges[prerequisite].append(item)
                    item_indegree[item] += 1
                elif target_group not in group_edges[source_group]:
                    group_edges[source_group].add(target_group)
                    group_indegree[target_group] += 1

        def topological_order(edges, indegree):
            ready = deque(node for node, degree in enumerate(indegree) if degree == 0)
            order = []
            while ready:
                node = ready.popleft()
                order.append(node)
                for neighbor in edges[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        ready.append(neighbor)
            return order

        group_order = topological_order(group_edges, group_indegree)
        item_order = topological_order(item_edges, item_indegree)
        if len(group_order) != m or len(item_order) != n:
            return []

        items_by_group = [[] for _ in range(m)]
        for item in item_order:
            items_by_group[groups[item]].append(item)
        return [item for group_id in group_order for item in items_by_group[group_id]]
