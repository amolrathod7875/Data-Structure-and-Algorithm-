class Solution:
    def checkPossibility(self, nums: list[int]) -> bool:
        found_drop = False
        for index in range(1, len(nums)):
            if nums[index - 1] <= nums[index]:
                continue
            if found_drop:
                return False
            found_drop = True

            can_lower_left = index == 1 or nums[index - 2] <= nums[index]
            can_raise_right = index == len(nums) - 1 or nums[index - 1] <= nums[index + 1]
            if not (can_lower_left or can_raise_right):
                return False

        return True
