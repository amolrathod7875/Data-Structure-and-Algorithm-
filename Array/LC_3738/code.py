class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        right_run = [1] * n + [0]
        for index in range(n - 2, -1, -1):
            if nums[index] <= nums[index + 1]:
                right_run[index] = right_run[index + 1] + 1

        best = 1
        left_run = 0
        for index in range(n):
            right = right_run[index + 1]
            length = 1 + max(left_run, right)
            if 0 < index < n - 1 and nums[index - 1] <= nums[index + 1]:
                length = left_run + 1 + right
            best = max(best, length)

            if index > 0 and nums[index - 1] <= nums[index]:
                left_run += 1
            else:
                left_run = 1

        return best
