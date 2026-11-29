class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        parent = list(range(n))
        size = [1] * n
        members = [1 << person for person in range(n)]
        blocked = [0] * n
        for a, b in restrictions:
            blocked[a] |= members[b]
            blocked[b] |= members[a]

        def find(person: int) -> int:
            while person != parent[person]:
                parent[person] = parent[parent[person]]
                person = parent[person]
            return person

        accepted = []
        for a, b in requests:
            first, second = find(a), find(b)
            if first == second:
                accepted.append(True)
                continue
            # Restrictions are symmetric, so one direction detects every conflict.
            if blocked[first] & members[second]:
                accepted.append(False)
                continue
            if size[first] < size[second]:
                first, second = second, first
            parent[second] = first
            size[first] += size[second]
            members[first] |= members[second]
            blocked[first] |= blocked[second]
            accepted.append(True)
        return accepted
