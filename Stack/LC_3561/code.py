class Solution:
    def resultingString(self, s: str) -> str:
        remaining = []
        for char in s:
            if remaining and abs(ord(remaining[-1]) - ord(char)) in (1, 25):
                remaining.pop()
            else:
                remaining.append(char)
        return ''.join(remaining)
