class Solution:
    # Rotates the square matrix by 90 degrees clockwise.
    def rotate(self, matrix: list[list[int]]) -> None:
        n: int = len(matrix)
        rotated: list[list[int]] = [[0] * n for _ in range(n)]

        # Place each value at its clockwise-rotated destination.
        for row in range(n):
            for col in range(n):
                rotated[col][n - 1 - row] = matrix[row][col]

        # Copy the rotated arrangement back into the original matrix.
        for row in range(n):
            for col in range(n):
                matrix[row][col] = rotated[row][col]


# Prints one matrix row.
def print_row(row: list[int]) -> None:
    print(row)


# Prints the matrix row by row.
def print_matrix(matrix: list[list[int]]) -> None:
    for row in matrix:
        print_row(row)


# Driver code
def main() -> None:
    matrix: list[list[int]] = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16],
    ]

    # instance for class Solution
    sol: Solution = Solution()

    sol.rotate(matrix)
    print_matrix(matrix)


# Run the driver only when this file is executed directly.
if __name__ == "__main__":
    main()