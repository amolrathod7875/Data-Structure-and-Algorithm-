class Solution:
    def replaceDigits(self, s: str) -> str:
        result = list(s)

        for index in range(1, len(s), 2):
            result[index] = chr(ord(s[index - 1]) + int(s[index]))

        return "".join(result)
