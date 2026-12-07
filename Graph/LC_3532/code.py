from typing import List


class Solution:
    def pathExistenceQueries(
        self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]
    ) -> List[bool]:
        component = [0] * n
        for node in range(1, n):
            gap = nums[node] - nums[node - 1]
            component[node] = component[node - 1] + (gap > maxDiff)

        return [component[u] == component[v] for u, v in queries]
