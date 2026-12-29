class Solution:
    def dfs(self,root,temp):
        if(root is None):
            return(None)
        
        if(root.left is None and root.right is None):
            temp.append(root.val)
            return(None)
        
        root.left=self.dfs(root.left,temp)
        root.right=self.dfs(root.right,temp)
        return(root)
        
    def findLeaves(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans=[]

        while(root is not None):
            temp=[]
            root=self.dfs(root,temp)
            ans.append(temp)
        return(ans)
        