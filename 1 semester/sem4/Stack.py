class Stack:
    def __init__(self):
        self.array = []
        
    def push(self, x):
        self.array.append(x)
    
    def pop(self):
        if self.array:
            self.array.pop()
        else:
            return None
        
    def top(self):
        if self.array:
            return self.array[-1]
        else:
            return None
        

A = Stack()

print(A.pop())
A.push(5)
A.push(3)
A.pop()
print(A.top())