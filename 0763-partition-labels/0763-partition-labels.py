class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        dic = {}
        for i in range(len(s)):
            dic[s[i]] = i

        start = 0
        end =0
        res =[]
        for j in range(len(s)):
            end = max(end,dic.get(s[j]))


            if j==end:
                length = end-start+1
                res.append(length)
                start = end+1
        return res
        

        