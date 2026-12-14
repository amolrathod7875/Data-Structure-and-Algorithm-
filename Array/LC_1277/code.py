class Solution:
    def countSquares(self, matrix: list[list[int]]) -> int:
        width = len(matrix[0])
        previous = [0] * (width + 1)
        total = 0

        for row in matrix:
            current = [0] * (width + 1)
            for column, value in enumerate(row, start=1):
                if value:
                    largest_side = 1 + min(
                        previous[column - 1],
                        previous[column],
                        current[column - 1],
                    )
                    current[column] = largest_side
                    total += largest_side
            previous = current

        return total
