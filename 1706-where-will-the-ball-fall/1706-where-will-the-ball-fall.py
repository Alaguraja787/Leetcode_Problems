class Solution:
    def findBall(self, grid: list[list[int]]) -> list[int]:
        ans = []
        m = len(grid)
        n = len(grid[0])

        for i in range(n):
            col = i
            stuck = False
            for j in range(m):

                if grid[j][col] == 1:
                    if col+1>=n or grid[j][col+1] == -1:
                        stuck = True
                        break
                    col +=1
                    
    

                else:
                    if col-1<0 or grid[j][col-1]== 1:
                        stuck = True
                        break
                    col -=1
            if stuck:
                ans.append(-1)
            else:
                ans.append(col)
        return ans



        