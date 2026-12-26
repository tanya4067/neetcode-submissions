class Solution:
    def dfsTemp(self,root,ans1):
        if root is None:
            return

        if(root.left is None and root.right is None):
            ans1.append(root.val)
        self.dfsTemp(root.left,ans1)
        self.dfsTemp(root.right,ans1)
    
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        ans1,ans2=[],[]
        self.dfsTemp(root1,ans1)
        self.dfsTemp(root2,ans2)
        print(ans1)
        print(ans2)

        if(len(ans1)==len(ans2)):
            i=0
            while(i<len(ans1)):
                if(ans1[i]!=ans2[i]):
                    return(False)
                i+=1
        else:
            return(False)
        return(True)
        