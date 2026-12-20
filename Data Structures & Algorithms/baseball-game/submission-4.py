class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack=[]
        ans=0
        for i in operations:
            n=len(stack)-1
            if(i=="+"):
                ans=stack[n]+stack[n-1]
                stack.append(ans)
            elif(i=="C"):
                stack.pop(n)
            elif(i=="D"):
                ans=2*stack[n]
                stack.append(ans)
            else:
                stack.append(int(i))
        temp=0
        print(stack)
        for i in stack:
            temp+=i
        return(temp)

        