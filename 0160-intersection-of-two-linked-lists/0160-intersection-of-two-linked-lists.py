# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        length1 = 0
        length2 = 0
        
        temp1 = headA
        temp2 = headB
        while (temp1 !=None):
            length1 +=1
            temp1 = temp1.next

        while (temp2 != None):
            length2 +=1
            temp2 = temp2.next

        diff = abs(length1-length2)
        if length1 > length2:
            temp = headA
            while diff != 0:
                temp = temp.next
                diff -=1

            ttt = headB
            while ttt != None and temp != None:
                if ttt == temp:
                    return ttt
                ttt = ttt.next
                temp = temp.next

        else:
            temp = headB
            while diff != 0:
                temp = temp.next
                diff -=1

            ttt = headA
            while ttt != None and temp != None:
                if ttt == temp:
                    return ttt
                ttt = ttt.next
                temp = temp.next



