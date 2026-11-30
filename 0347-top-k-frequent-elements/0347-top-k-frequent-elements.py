class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        for i in nums:
            freq[i] = freq.get(i,0)+1
        reversed_freq = dict(sorted(freq.items(), key=lambda item:item[1], reverse =True))
        ans = list(reversed_freq.keys())[:k]
        return ans
        