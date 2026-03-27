class stack():
    def __init__ (self):
        self.items=[]
    def isempty (self):
        return self.items==0
    def push (self,element):
        self.items.append(element)
    def pop (self):
        if self.isempty ():
            return"stack is empty"
        return self.items.pop()
    def peek(self):
        if self.isempty():
            return"stack is empty"
        return self.items[-1]
    def display (self):
        return self.items
    def size (self):
        return len (self.items)

s = stack()
print ("push operations")
s.push(10)
s.push(20)
s.push(30)
print ("display stack size:", s.size())
print ("contents of stack :", s.display())
print ("peek element is :", s.peek())
s.pop ()
s.pop ()
print ("contents", s.display())
print ("size", s.size())
print ("peek element", s.peek())
