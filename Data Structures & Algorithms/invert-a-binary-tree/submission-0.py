class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        stack=[]
        ans=[]
        stack.append(root)

        while(stack):
            temp=stack.pop(0)
            if(temp!=None):
                ans.append(temp)
                temp.left,temp.right=temp.right,temp.left
                if(temp.right):
                    stack.append(temp.right)

                if(temp.left):
                    stack.append(temp.left)
        return(root)
        
        