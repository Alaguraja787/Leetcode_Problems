class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        level = 0
        res = []
        for ch in s:
            if ch==")":
                level -=1
            if level>0:
                res.append(ch)
            if ch=="(":
                level +=1
            
        return "".join(res)
        