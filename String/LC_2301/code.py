from collections import defaultdict
from typing import List


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        replacements = defaultdict(set)
        for old, new in mappings:
            replacements[old].add(new)

        masks = defaultdict(int)
        for index, original in enumerate(sub):
            bit = 1 << index
            masks[original] |= bit
            for replacement in replacements[original]:
                masks[replacement] |= bit

        complete_match = 1 << (len(sub) - 1)
        matched = 0
        for char in s:
            # Bit i represents a match of sub[:i + 1] ending here.
            matched = ((matched << 1) | 1) & masks[char]
            if matched & complete_match:
                return True

        return False
