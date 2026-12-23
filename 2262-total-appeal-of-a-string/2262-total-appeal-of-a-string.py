
class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        dic = {}
        total = 0
        curr = 0

        for i in range(n):
            prev = dic.get(s[i], -1)

            curr += i - prev
            total += curr

            dic[s[i]] = i

        return total
