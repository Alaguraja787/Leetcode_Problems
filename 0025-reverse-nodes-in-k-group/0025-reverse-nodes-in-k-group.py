# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy = ListNode(0)
        dummy.next = head
        prevgroup = dummy

        while True:
            kth = prevgroup
            for i in range(0,k):
                kth = kth.next
                if (kth==None):
                    return dummy.next

            nextgroup = kth.next
            prev = nextgroup
            curr = prevgroup.next

            while(curr != nextgroup):
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp

            temp= prevgroup.next

            prevgroup.next = kth

            prevgroup = temp
       
        


        