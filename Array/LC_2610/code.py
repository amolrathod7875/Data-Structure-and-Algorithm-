from collections import defaultdict
from typing import List


class Solution:
    def findMatrix(self, nums: List[int]) -> List[List[int]]:
        occurrences = defaultdict(int)
        rows = []

        for value in nums:
            row_index = occurrences[value]
            if row_index == len(rows):
                rows.append([])
            rows[row_index].append(value)
            occurrences[value] += 1

        return rows
