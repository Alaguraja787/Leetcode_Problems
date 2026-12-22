class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        dp =  [[0 for _ in range(n)] for _ in range(m)]

        dp[0][0] = grid[0][0]

        for i in range(m):
            for j in range(n):
                if i==0 and j==0:
                    continue
                
                left = float('inf')
                top = float('inf')
                if i>0:
                    top = dp[i-1][j]
                if j>0:
                    left = dp[i][j-1]
                
                dp[i][j] = grid[i][j] + min(left, top)
        print(dp)
        return dp[-1][-1]


        