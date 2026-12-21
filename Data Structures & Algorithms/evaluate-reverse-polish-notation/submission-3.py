class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        n=len(tokens)
        stack=[]

        for i in tokens:
            if(i in ("+","-","/","*")):
                a=stack.pop()
                b=stack.pop()

                if(i=="+"):
                    result=a+b
                elif(i=="-"):
                    result=b-a
                elif(i=="*"):
                    result=a*b
                elif(i=="/"):
                    quotient=abs(b)//abs(a)
                    result = -quotient if (b < 0) != (a < 0) else quotient
                stack.append(result)
            else:
                stack.append(int(i))

        
        return(stack[-1])

        