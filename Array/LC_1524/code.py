class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        # The empty prefix is even.
        counts = [1, 0]
        parity = 0
        total = 0
        for number in arr:
            parity ^= number & 1
            total += counts[1 - parity]
            counts[parity] += 1
        return total % 1_000_000_007
