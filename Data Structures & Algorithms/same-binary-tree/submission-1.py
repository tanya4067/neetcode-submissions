# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def compare(p,q):
            if p is None and q is None:
                return(True)
            if(p is None or q is None):
                return(False)
            if(p.val!=q.val):
                return(False)
            
            left=compare(p.left,q.left)
            right=compare(p.right,q.right)

            return(left and right)


        ans=compare(p,q)
        print("Ans: ",ans)
        return(ans)
        