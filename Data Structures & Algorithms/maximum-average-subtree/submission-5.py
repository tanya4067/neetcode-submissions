class Solution:
    def dfs(self,root,temp):
        if(root is None):
            return([0,0])
        
        if(root.left is None and root.right is None):
            temp.append(root.val)
            return([root.val,1])
        
        left=self.dfs(root.left,temp)
        right=self.dfs(root.right,temp)

        tempSum=left[0]+right[0]+root.val
        tempCount=left[1]+right[1]+1

        temp.append(tempSum/tempCount)

        return([tempSum,tempCount])
    
    def maximumAverageSubtree(self, root: Optional[TreeNode]) -> float:
        temp=[]
        k=self.dfs(root,temp)
        ans=sorted(temp)
        return(ans[-1])


        