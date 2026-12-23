class Solution:
    def findBall(self, grid: list[list[int]]) -> list[int]:

        m = len(grid)
        n = len(grid[0])

        res = []

        for ball in range(n):

            col = ball

            for row in range(m):

                next_col = col + grid[row][col]

                # Boundary check
                if next_col < 0 or next_col >= n:
                    col = -1
                    break

                # V shape check
                if grid[row][col] != grid[row][next_col]:
                    col = -1
                    break

                col = next_col

            res.append(col)

        return res