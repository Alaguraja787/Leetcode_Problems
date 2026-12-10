class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        dic = {}
        res = []
        for i in nums:
            dic[i] = dic.get(i,0)+1

        dic = dict(sorted(dic.items(), key=lambda x:x[1], reverse=True))
        for i in range(k):
            res.append(list(dic.keys())[i])
        return res

        