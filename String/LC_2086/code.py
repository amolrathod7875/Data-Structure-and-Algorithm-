class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        buckets = 0
        last_bucket = -2
        n = len(hamsters)

        for index, cell in enumerate(hamsters):
            if cell != 'H' or last_bucket == index - 1:
                continue

            # A bucket to the right can also feed the next hamster.
            if index + 1 < n and hamsters[index + 1] == '.':
                last_bucket = index + 1
            elif index > 0 and hamsters[index - 1] == '.':
                last_bucket = index - 1
            else:
                return -1

            buckets += 1

        return buckets
