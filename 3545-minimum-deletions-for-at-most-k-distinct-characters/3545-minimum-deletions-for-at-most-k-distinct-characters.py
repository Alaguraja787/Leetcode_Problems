class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        dic = {}
        for i in s:
            dic[i] = dic.get(i,0)+1
        
        if len(dic)<=k:
            return 0

        dic = dict(sorted(dic.items(), key=lambda x:x[1] , reverse=True))

        count = len(dic)
        ans = 0
        while count>k:
            key, value = dic.popitem()
            ans +=value
            count = len(dic)
        return ans 


        
        