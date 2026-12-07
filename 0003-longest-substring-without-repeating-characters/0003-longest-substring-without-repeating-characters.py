class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if (s==""):
            return 0
        count = 0
        start = 0
        dic = {}
        for i,ch in enumerate(s):
            if (ch in dic and dic[ch]>=start):
                start = dic[ch]+1
            dic[ch] = i
            count = max(count, i-start+1)
        return count


        



        