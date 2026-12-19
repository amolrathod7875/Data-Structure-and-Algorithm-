from itertools import accumulate


class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        num_prefix = list(accumulate(nums, initial=0))
        cost_prefix = list(accumulate(cost, initial=0))
        dp = [0] * (n + 1)

        for start in range(n - 1, -1, -1):
            cost_before = cost_prefix[start]
            start_fee = k * (cost_prefix[n] - cost_before)

            best = min(
                num_prefix[end] * (cost_prefix[end] - cost_before) + dp[end]
                for end in range(start + 1, n + 1)
            )
            dp[start] = start_fee + best

        return dp[0]
