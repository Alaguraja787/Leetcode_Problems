# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        arr1 = []
        arr2 = []
        self.inorder(root1,arr1)
        self.inorder(root2,arr2)
        if arr1 == arr2:
            return True
        return False

    def inorder(self,root,arr):

        if root == None:
            return 
        if root.left == None and root.right == None:
            arr.append(root.val)
            return 



        self.inorder(root.left, arr)
        self.inorder(root.right, arr)
            

        
        
        