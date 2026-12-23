# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        arr = []
        temp = head
        while temp:
            arr.append(temp.val)
            temp = temp.next
        i = 0
        j = len(arr)-1
        max_sum = float('-inf')
        while i<j:
            num = arr[i]+arr[j]
            max_sum = max(num, max_sum)
            i+=1
            j-=1
        return max_sum

        