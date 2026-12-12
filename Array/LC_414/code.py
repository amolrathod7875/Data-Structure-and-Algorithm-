class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        missing = float("-inf")
        first = second = third = missing

        for num in nums:
            if num in (first, second, third):
                continue
            if num > first:
                first, second, third = num, first, second
            elif num > second:
                second, third = num, second
            elif num > third:
                third = num

        return first if third == missing else third
