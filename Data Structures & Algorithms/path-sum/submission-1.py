# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def dfs(self,root,temp,ans,targetSum):
        if(root is None):
            return
        
        if(root.left is None and root.right is None):
            temp.append(root.val)
            ans.append(temp.copy())
            temp.pop()
            return
        
        temp.append(root.val)
        self.dfs(root.left,temp,ans,targetSum)
        self.dfs(root.right,temp,ans,targetSum)
        temp.pop()

    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        temp,ans=[],[]
        self.dfs(root,temp,ans,targetSum)
        # print(ans)
        for i in ans:
            x=sum(i)
            if(x==targetSum):
                return(True)
        return(False)
        