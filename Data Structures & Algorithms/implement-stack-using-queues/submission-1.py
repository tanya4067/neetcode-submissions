class MyStack:

    def __init__(self):
        self.stack=[]
        

    def push(self, x: int) -> None:
        self.stack.append(x)
        

    def pop(self) -> int:
        if(self.empty):
            return(self.stack.pop(len(self.stack)-1))
        return
        

    def top(self) -> int:
        n=len(self.stack)
        return(self.stack[n-1])
        

    def empty(self) -> bool:
        n=len(self.stack)
        if(n==0):
            return True
        return False
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()