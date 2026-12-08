class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        res = []
        string = ""
        for i in digits:
            string+=str(i)
        num = int(string)+1
        new_str = str(num)
        for j in new_str:
            res.append(int(j))
        return res

        