class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []
        queue = [root]
        result = []
        flag = False

        while queue:
            level = []
            n = len(queue)

            for i in range(n):
                node = queue.pop(0)
                level.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            if flag == True:
                level.reverse()

            result.append(level)
            flag = not flag
            
        return result
            
