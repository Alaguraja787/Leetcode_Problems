class Solution:
    def maxJump(self, stones: list[int]) -> int:
        dp = [0]*len(stones)
        dp[1] = stones[1] - stones[0]

        for i in range(2,len(stones)):
            dp[i] = max(dp[i-1], stones[i]-stones[i-2])
        return dp[-1]
        