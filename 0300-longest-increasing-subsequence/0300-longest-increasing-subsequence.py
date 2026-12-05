class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        maxi = 1
        dp = [1]*len(nums)
        for i in range(1,len(nums)):
            for j in range(0,i+1):
                if (nums[j]<nums[i]):
                    dp[i] = max(dp[i], dp[j]+1)
                    maxi = max(maxi,dp[i])
        return maxi

        