class Solution:
    def dfs(self,root,target):
        if(root is None):
            return([True,-1])

        if(root.left is None and root.right is None):
            self.count+=1
            return([True,root.val])

        left=self.dfs(root.left,root.val)
        right=self.dfs(root.right,root.val)

        left_ok=left[0] and (root.left is None or root.left.val == root.val)
        right_ok=right[0] and (root.right is None or root.right.val==root.val)

        if(left_ok and right_ok):
            self.count+=1
            return([True,root.val])

        return([False,root.val])       
    def countUnivalSubtrees(self, root: Optional[TreeNode]) -> int:
        self.count=0
        if(root is None):
            return(0)
        k=self.dfs(root,root.val)
        print("k: ",k)
        
        return(self.count)
        

        