# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDiffInBST(self, root: TreeNode | None) -> int:
        arr = []
        self.inorder(root,arr)
        mini = float('inf')
        for i in range(len(arr)-1):
            for j in range(i+1,len(arr)):
                mini = min(mini, abs(arr[i]-arr[j]))
        return mini


    def inorder(self,root, arr):
        if root==None:
            return

        self.inorder(root.left,arr)
        arr.append(root.val)
        self.inorder(root.right,arr)
  
    



        