# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        arr = []
        self.dfs(root,arr)
        for i in range(len(arr)-1):
            if (arr[i]>=arr[i+1]):
                return False
        return True
        
    
    def dfs(self,root, arr):
        if root==None:
            return
        self.dfs(root.left,arr)
        arr.append(root.val)
        self.dfs(root.right,arr)

        

        