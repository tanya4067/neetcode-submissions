# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getLonelyNodes(self, root: Optional[TreeNode]) -> List[int]:
        def dfs(root,ans):
            if(root is None):
                return
            
            if(root.left is None and root.right):
                ans.append(root.right.val)
            
            if(root.right is None and root.left):
                ans.append(root.left.val)

            dfs(root.left,ans)
            dfs(root.right,ans)
        
        ans=[]
        dfs(root,ans)
        return(ans)

        
