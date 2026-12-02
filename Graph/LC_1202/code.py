from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))
        size = [1] * len(s)

        def find(index: int) -> int:
            while index != parent[index]:
                parent[index] = parent[parent[index]]
                index = parent[index]
            return index

        for left, right in pairs:
            left, right = find(left), find(right)
            if left == right:
                continue
            if size[left] < size[right]:
                left, right = right, left
            parent[right] = left
            size[left] += size[right]

        characters = defaultdict(list)
        roots = [find(index) for index in range(len(s))]
        for root, character in zip(roots, s):
            characters[root].append(character)
        for group in characters.values():
            group.sort(reverse=True)

        return ''.join(characters[root].pop() for root in roots)
