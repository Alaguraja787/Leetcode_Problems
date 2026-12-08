class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        i=0
        j=0
        k=0
        res=[0]*len(nums1)
        while i<m and j<n:
            if nums1[i]<nums2[j]:
                res[k]=nums1[i]
                i+=1
                k+=1
            else:
                res[k]=nums2[j]
                j+=1
                k+=1
        
        while i<m:
            res[k]=nums1[i]
            i+=1
            k+=1

        while j<n:
            res[k]=nums2[j]
            j+=1
            k+=1

        for i in range(len(res)):
            nums1[i]=res[i]


        