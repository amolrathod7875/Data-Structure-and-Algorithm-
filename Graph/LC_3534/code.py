from typing import List


class Solution:
    def pathExistenceQueries(
        self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]
    ) -> List[int]:
        order = sorted(range(n), key=nums.__getitem__)
        values = [nums[node] for node in order]
        rank = [0] * n
        component = [0] * n
        farthest = [0] * n

        right = 0
        for left, node in enumerate(order):
            rank[node] = left
            if left:
                gap = values[left] - values[left - 1]
                component[left] = component[left - 1] + (gap > maxDiff)

            while right + 1 < n and values[right + 1] - values[left] <= maxDiff:
                right += 1
            farthest[left] = right

        # Sorted order makes the farthest one-edge reach nondecreasing.
        # jumps[k][i] gives the farthest rank reachable in 2**k steps.
        jumps = [farthest]
        for _ in range(n.bit_length() - 1):
            previous = jumps[-1]
            jumps.append([previous[next_rank] for next_rank in previous])

        answers = []
        for u, v in queries:
            left, right = rank[u], rank[v]
            if left > right:
                left, right = right, left

            if left == right:
                answers.append(0)
            elif component[left] != component[right]:
                answers.append(-1)
            elif farthest[left] >= right:
                answers.append(1)
            else:
                steps = 0
                for level in range(len(jumps) - 1, -1, -1):
                    next_rank = jumps[level][left]
                    if next_rank < right:
                        left = next_rank
                        steps += 1 << level
                answers.append(steps + 1)

        return answers
