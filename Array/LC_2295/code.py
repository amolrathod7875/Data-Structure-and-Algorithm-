from typing import List


class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        index_by_value = {value: index for index, value in enumerate(nums)}

        for old, new in operations:
            index = index_by_value.pop(old)
            nums[index] = new
            index_by_value[new] = index

        return nums
