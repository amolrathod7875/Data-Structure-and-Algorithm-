class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows, columns = len(land), len(land[0])
        groups = []

        for row in range(rows):
            for column in range(columns):
                if not land[row][column]:
                    continue
                if row > 0 and land[row - 1][column]:
                    continue
                if column > 0 and land[row][column - 1]:
                    continue

                # A top-left corner has no farmland immediately above or left.
                bottom = row
                while bottom + 1 < rows and land[bottom + 1][column]:
                    bottom += 1

                right = column
                while right + 1 < columns and land[row][right + 1]:
                    right += 1

                groups.append([row, column, bottom, right])

        return groups
