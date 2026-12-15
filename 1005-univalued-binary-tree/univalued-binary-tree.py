# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isUnivalTree(self, root: TreeNode | None) -> bool:
        if root is None:
            return True
        
        if root.left is not None:
            if root.val != root.left.val:
                return False
            
        
        if root.right is not None:
            if root.val != root.right.val:
                return False
            
        l = self.isUnivalTree(root.left)
        r = self.isUnivalTree(root.right)

        return l and r
