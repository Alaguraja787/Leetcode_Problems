class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        res = []
        for i in nums:
            res.append(str(i))
        count = 0
        for j in res:
            if len(j)%2==0:
                count+=1
        return count

            


        