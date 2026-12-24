"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def temp(self,root,ans):
        if(root is None):
            return
        
        for i in root.children:
            self.temp(i,ans)
        
        ans.append(root.val)

    def postorder(self, root: 'Node') -> List[int]:
        ans=[]
        self.temp(root,ans)
        
        return(ans)
        