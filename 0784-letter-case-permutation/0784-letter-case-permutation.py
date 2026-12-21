class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        
        res = [""]
        for ch in s:
            temp = []
            for word in res:
                if ch.isalpha():
                    temp.append(word+ch.lower())
                    temp.append(word+ch.upper())
                else:
                    temp.append(word+ch)
            res = temp
        return res
