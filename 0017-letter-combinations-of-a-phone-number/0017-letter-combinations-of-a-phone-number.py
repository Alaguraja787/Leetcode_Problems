class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if digits=="":
            return []
        
        dic = {
            2 : "abc",
            3: "def",
            4: "ghi",
            5: "jkl",
            6: "mno",
            7: "pqrs",
            8: "tuv",
            9 : "wxyz"
        }

        combination = [""]
        for digit in digits:
            new_comb = []
            for com in combination:
                for letter in dic[int(digit)]:
                    new_comb.append(com + letter)
            combination = new_comb
        return combination
        