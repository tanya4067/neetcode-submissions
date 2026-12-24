# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def temp(self,root,ans):
        if(root is None):
            return(0)
        if(root.left==None and root.right==None):
            return(1)
        
        
        return(1+max(self.temp(root.left,ans),self.temp(root.right,ans)))
        
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        ans=[]
        k=self.temp(root,ans)
        print("k: ",k)
        return(k)
        