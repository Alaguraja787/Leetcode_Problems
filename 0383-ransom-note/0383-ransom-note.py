class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        dic = {}
        if (len(magazine)<len(ransomNote)):
            return False
        else:
            for i in magazine:
                dic[i] = dic.get(i,0)+1
            for i in ransomNote:
                if i in dic and dic[i]>0:
                    dic[i] -=1
                else:
                    return False
            return True

        