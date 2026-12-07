class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if (s==""):
            return 0
        dp = [0]*len(s)
        dic = {}
        start = 0
        for i, ch in enumerate(s):
            if (ch in dic and dic[ch]>=start):
                start = dic[ch]+1
            dic[ch] = i
            dp[i] = i-start+1
        return max(dp)
        



        