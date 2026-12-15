class Solution(object):
    def invertTree(self, root):
        if root == None:
            return None

        root.left , root.right = root.right , root.left
        
        left_root = self.invertTree(root.left)
        right_root = self.invertTree(root.right)

        return root