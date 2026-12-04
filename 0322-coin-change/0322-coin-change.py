class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        if (coins==[]):
            return -1

        mat = [[-1 for _ in range(amount+1)] for _ in range(len(coins))]

        for i in range(len(coins)):
            mat[i][0] = 0
        for i in range(1, amount+1):
            if (i%coins[0]==0):
                mat[0][i] = i//coins[0]
            else:
                mat[0][i] = amount+1
        for i in range(1,len(coins)):
            for j in range(1,amount+1):
                if (j<coins[i]):
                    mat[i][j] = mat[i-1][j]
                else:
                    mat[i][j] = min(mat[i-1][j] , 1+mat[i][j-coins[i]])
        
        ans = mat[len(coins)-1][amount]
        if (ans==(amount+1)):
            return -1
        else:
            return ans



        