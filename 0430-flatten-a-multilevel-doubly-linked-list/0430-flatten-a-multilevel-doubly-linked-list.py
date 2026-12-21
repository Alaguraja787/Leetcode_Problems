"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        arr = []
        stack = []
        self.backtrack(head,arr,stack)
        
        if len(arr)>1:
            head = Node(arr[0])
            node = head

            for i in range(1,len(arr)):
                new_node = Node(arr[i])
                node.next = new_node
                new_node.prev = node
                node = new_node
            return head
        return None



    def backtrack(self,curr, arr,stack):
        while curr !=None:
            arr.append(curr.val)
            
            if curr.child != None:
                if curr.next is not None:
                    stack.append(curr.next)
                curr = curr.child

            else:
                curr = curr.next
        
        while len(stack) != 0:
            new_list = stack.pop()
            temp = new_list
            while temp != None:
                arr.append(temp.val)
                temp = temp.next
        
            
        



        


    
        