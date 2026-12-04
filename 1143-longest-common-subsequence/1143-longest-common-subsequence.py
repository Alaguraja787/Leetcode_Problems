class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        

        def solution(text1, text2):
            mat = [[0 for _ in range(len(text1)+1)] for _ in range(len(text2)+1)]

            for i in range(1,len(text2)+1):
                for j in range(1,len(text1)+1):
                    if (text2[i-1] != text1[j-1]):
                        mat[i][j] = max(mat[i-1][j] , mat[i][j-1])
                    else:
                        mat[i][j] = 1+mat[i-1][j-1]
            
            return mat[-1][-1]
        if (len(text1)<len(text2)):
            return (solution(text2, text1))
        else:
            return solution(text1,text2)
        
                


        