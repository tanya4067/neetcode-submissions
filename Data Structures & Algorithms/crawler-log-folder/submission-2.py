class Solution:
    def minOperations(self, logs: List[str]) -> int:

        stack=[]

        for i in logs:
            n=len(stack)
            if(i=="../" ):
                if(n!=0):
                    stack.pop(n-1)
            elif(i=="./"):
                continue
            else:
                stack.append(i)
        print(stack)
        return(len(stack))
        