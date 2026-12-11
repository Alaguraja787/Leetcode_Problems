class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows==1:
            return s
        res=[""]*numRows
        curr=0
        for i in s:
            res[curr]+=i
            if curr==0:
                step=1
            elif curr==len(res)-1:
                step=-1
            curr+=step
        return "".join(res)