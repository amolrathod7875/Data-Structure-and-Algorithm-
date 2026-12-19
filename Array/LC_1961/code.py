class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        matched = 0
        for word in words:
            if not s.startswith(word, matched):
                return False
            matched += len(word)
            if matched == len(s):
                return True
        return False
