class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        # Any connected network needs at least n - 1 cables.
        if len(connections) < n - 1:
            return -1

        parent = list(range(n))
        size = [1] * n
        components = n

        def find(node: int) -> int:
            while node != parent[node]:
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node

        for a, b in connections:
            first, second = find(a), find(b)
            if first == second:
                continue
            if size[first] < size[second]:
                first, second = second, first
            parent[second] = first
            size[first] += size[second]
            components -= 1

        return components - 1
