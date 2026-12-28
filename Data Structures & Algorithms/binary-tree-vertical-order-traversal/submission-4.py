class Solution:
    def verticalOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        stack,ans=[],[]
        if(root is None):
            return([])
        stack.append([root,0])
        c=0

        tempMap=dict()

        while(stack):
            temp=stack.pop(0)
            n=temp[0].val
            count=temp[1]

            x=[]
            if(count in tempMap):
                x=tempMap.get(count)
            x.append(n)
            tempMap[count]=x

            if(temp[0].left):
                stack.append([temp[0].left,temp[1]-1])
            
            if(temp[0].right):
                stack.append([temp[0].right,temp[1]+1])
            
        k=sorted(tempMap)
        for i in k:
            ans.append(tempMap[i])    
                
        return(ans)
        