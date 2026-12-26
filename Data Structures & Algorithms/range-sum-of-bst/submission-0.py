# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def dfsTemp(self,root,low,high,ans):
        if(root is None):
            return
        
        x=root.val
        if(x>=low and x<=high):
            temp=ans[-1]
            ans.append(temp+x)
        
        self.dfsTemp(root.left,low,high,ans)
        self.dfsTemp(root.right,low,high,ans)

    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        ans=[0]
        self.dfsTemp(root,low,high,ans)
        print(ans)

        return(ans[-1])
        