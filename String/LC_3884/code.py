class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        last = len(s) - 1
        # Every pair repeats in reverse after the midpoint.
        for index in range((len(s) + 1) // 2):
            if s[index] == s[last - index]:
                return index
        return -1
