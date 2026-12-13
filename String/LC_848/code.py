class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        result = list(s)
        base = ord("a")
        suffix_shift = 0

        for index in range(len(s) - 1, -1, -1):
            suffix_shift = (suffix_shift + shifts[index]) % 26
            position = ord(s[index]) - base
            result[index] = chr(base + (position + suffix_shift) % 26)

        return "".join(result)
