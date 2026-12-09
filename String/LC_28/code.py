class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        prefix = [0] * len(needle)
        matched = 0
        for index in range(1, len(needle)):
            while matched and needle[index] != needle[matched]:
                matched = prefix[matched - 1]
            if needle[index] == needle[matched]:
                matched += 1
            prefix[index] = matched

        matched = 0
        for index, char in enumerate(haystack):
            while matched and char != needle[matched]:
                matched = prefix[matched - 1]
            if char == needle[matched]:
                matched += 1
                if matched == len(needle):
                    return index - matched + 1

        return -1
