class Solution:
    def findNearestRightNode(self, root: TreeNode, u: TreeNode) -> Optional[TreeNode]:
        queue=[]
        queue.append(root)
        ans=[]

        while(queue):
            temp=[]
            for i in range(len(queue)):
                x=queue.pop(0)
                temp.append(x)
                
                if(x.left):
                    queue.append(x.left)
                if(x.right):
                    queue.append(x.right)
            ans.append(temp)
        
        u=u.val
        for i in range(0,len(ans)):
            for j in range(0,len(ans[i])-1):
                if(ans[i][j].val == u):
                    if(ans[i][j+1]):
                        return(ans[i][j+1])
                    else:
                        return(None)

        return(None)
        
