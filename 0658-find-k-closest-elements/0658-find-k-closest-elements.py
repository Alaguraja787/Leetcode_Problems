class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        temp = []
        for i in arr:
            temp.append((abs(x-i),i))
        temp.sort()
        ans = []
        for j in range(k):
            ans.append(temp[j][1])
        return sorted(ans)