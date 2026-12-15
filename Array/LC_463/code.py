class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        perimeter = 0

        for row_index, row in enumerate(grid):
            for column, land in enumerate(row):
                if not land:
                    continue

                perimeter += 4
                # Each shared edge removes two sides from the total.
                if row_index > 0 and grid[row_index - 1][column]:
                    perimeter -= 2
                if column > 0 and row[column - 1]:
                    perimeter -= 2

        return perimeter
