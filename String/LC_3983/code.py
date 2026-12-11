class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False

        exact = 0
        with_one_change = 0

        for char in t:
            if s[with_one_change] == char:
                with_one_change += 1

            # Current char can match the next exact-prefix character by replacing it.
            with_one_change = max(with_one_change, exact + 1)
            if with_one_change == len(s):
                return True

            if s[exact] == char:
                exact += 1

        return False
