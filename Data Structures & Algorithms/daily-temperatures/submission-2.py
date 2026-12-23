class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        n=len(temperatures)
        ans=[0]*n

        for i in range(0,len(temperatures)):
            while(len(stack)!=0 and temperatures[stack[-1]]<temperatures[i]):
                idx=stack.pop()
                ans[idx]=-(idx-i)
            stack.append(i)
        
       
        return(ans)

        