class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0

        def dfs(node):
            if node is None:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            # candidate diameter with this node as the "highest" point
            self.res = max(self.res, left + right)

            # return height to parent
            return 1 + max(left, right)

        dfs(root)
        return self.res
            

        