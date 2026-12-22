class Solution:
    def partition(self, s: str) -> list[list[str]]:
        res = []
        path = []

        def backtrack(start):
            if start==len(s):
                res.append(path.copy())
                return 

            for end in range(start,len(s)):
                word = s[start:end+1]
                if word == word[::-1]:
                    path.append(word)
                    backtrack(end+1)
                    path.pop()
        backtrack(0)
        return res
        

            


            
    