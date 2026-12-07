# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy = ListNode(0)
        dummy.next = head
        groupprev = dummy

        while (True):
            kth = groupprev
            for i in range(0,k):
                kth = kth.next
                if (kth == None):
                    return dummy.next
            groupnext = kth.next
            curr = groupprev.next
            prev = groupnext

            while(curr != groupnext):
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            
            temp = groupprev.next
            groupprev.next = kth
            
            groupprev = temp
    
        


        