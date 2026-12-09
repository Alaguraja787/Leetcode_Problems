class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:

        ans1 = set(nums1)
        ans2 = set(nums2)
        res =[]
        for i in ans1:
            if i in ans2:
                res.append(i)
        return res
        