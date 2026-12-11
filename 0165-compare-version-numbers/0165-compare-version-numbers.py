
class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        v1 = version1.split('.')
        v2 = version2.split('.')

        n = max(len(v2), len(v1))

        for i in range(n):
            if (i<len(v1)):
                nums1 = int(v1[i])
            else:
                nums1 = 0

            if  i<len(v2):
                nums2 = int(v2[i])
            else:
                nums2 = 0
            
            if nums1>nums2:
                return 1
            elif nums1 < nums2:
                return -1
        return 0
