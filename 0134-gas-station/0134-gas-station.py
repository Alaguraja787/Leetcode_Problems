class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        p = 0
        s = 0
        for i in range(len(gas)):
            p +=gas[i]
            p-=cost[i]
            if p<0:
                p=0
                s=i+1
        return s