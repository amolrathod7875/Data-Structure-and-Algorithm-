class Solution:
    def smallestEquivalentString(self, s1: str, s2: str, baseStr: str) -> str:
        parent = list(range(26))
        first_letter = ord('a')

        def find(letter: int) -> int:
            while letter != parent[letter]:
                parent[letter] = parent[parent[letter]]
                letter = parent[letter]
            return letter

        for left, right in zip(s1, s2):
            left_root = find(ord(left) - first_letter)
            right_root = find(ord(right) - first_letter)
            parent[max(left_root, right_root)] = min(left_root, right_root)

        return ''.join(chr(first_letter + find(ord(letter) - first_letter))
                       for letter in baseStr)
