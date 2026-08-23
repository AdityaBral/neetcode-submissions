class MinStack:

    def __init__(self):
        self.stack=[]
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        

    def pop(self) -> None:
        self.stack.pop()
        

    def top(self) -> int:
       return self.stack[-1]
        

    def getMin(self) -> int:
        s1=[]
        mini=self.stack[-1]

        while len(self.stack):
            mini=min(mini,self.stack[-1])
            s1.append(self.stack.pop())

        while len(s1):
            self.stack.append(s1.pop())

        return mini
        
