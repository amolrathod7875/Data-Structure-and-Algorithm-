from collections import defaultdict
from typing import List


class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        balance = defaultdict(int)
        for source, target in pairs:
            graph[source].append(target)
            balance[source] += 1
            balance[target] -= 1

        start = next(
            (node for node, degree in balance.items() if degree == 1),
            pairs[0][0],
        )
        stack = [start]
        route = []

        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                route.append(stack.pop())

        route.reverse()
        return [[source, target] for source, target in zip(route, route[1:])]
