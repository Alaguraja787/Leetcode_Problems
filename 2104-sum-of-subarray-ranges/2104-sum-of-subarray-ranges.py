class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0
        n = len(nums)

        for i in range(n):
            mini = nums[i]
            maxi = nums[i]

            for j in range(i+1,n):
                maxi = max(maxi, nums[j])
                mini = min(mini, nums[j])

                total += maxi-mini
        return total