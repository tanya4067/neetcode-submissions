class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        n=len(s)
        for i in s:
            if(i=='(' or i=='{' or i=="["):
                stack.append(i)
            else:
                if(stack):      
                    x=stack.pop(len(stack)-1)
                    if(i==')' and x!='('):
                        return(False)
                    if(i=='}' and x!='{'):
                        return(False)
                    if(i==']' and x!='['):
                        return(False)
                else:
                    return(False)
        if(len(stack)>0):
            return(False)
        return(True)
        