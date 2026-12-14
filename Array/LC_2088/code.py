from collections.abc import Iterable


class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        width = len(grid[0])

        def count_direction(rows: Iterable[list[int]]) -> int:
            previous = [0] * (width + 2)
            total = 0

            for row in rows:
                current = [0] * (width + 2)
                for column, fertile in enumerate(row, start=1):
                    if fertile:
                        # Each smaller height also forms a pyramid at this apex.
                        height = 1 + min(
                            previous[column - 1],
                            previous[column],
                            previous[column + 1],
                        )
                        current[column] = height
                        total += height - 1
                previous = current

            return total

        return count_direction(reversed(grid)) + count_direction(grid)
