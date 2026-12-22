class MinStack:

    def __init__(self):
        self.stack=[]
        self.minStack=[]

    def push(self, val: int) -> None:
        self.stack.append(val)
        current_min=min(val,self.minStack[-1]) if self.minStack else val
        self.minStack.append(current_min)
        

    def pop(self) -> None:
        if(self.isEmpty):
            self.stack.pop()
            self.minStack.pop()
        

    def top(self) -> int:
        if(self.stack):
            return(self.stack[len(self.stack)-1])
        

    def getMin(self) -> int:
        ans=(self.minStack[-1])
        return(ans)
    
    def isEmpty(self) -> boolean:
        if(len(self.stack)!=0):
            return(True)
        return(False)
        
