class Stack:
    def __init__(self):
        self.items = []
    def push(self, data):
        self.items.append(data)
    def isEmpty(self):
        is_empty = False
        if(len(self.items) == 0):
            is_empty = True
        return is_empty
    def pop(self):
        #None이 뭐임?
        pop_object = None
        if(self.isEmpty()):
            print('stack is empty')
        else:
            pop_object = self.items.pop()
        return pop_object
    def peek(self):
        if(self.isEmpty()):
            print('stack is empty')
            return None
        else:
            return self.items[-1]
        

stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
stack.push(4)
stack.push(5)
print(stack.pop())
print(stack.isEmpty())
print(stack.peek())