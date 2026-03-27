class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # Push
    def push(self, data):
        new = Node(data)
        new.next = self.top
        self.top = new

    # Pop
    def pop(self):
        if self.top is None:
            return None
        val = self.top.data
        self.top = self.top.next
        return val

    # Peek
    def peek(self):
        return self.top.data if self.top else None

    # Check empty
    def is_empty(self):
        return self.top is None
#2. Parentheses Checker
def is_balanced(expr):
    stack = Stack()
    pairs = {')': '(', '}': '{', ']': '['}

    for ch in expr:
        if ch in "({[":
            stack.push(ch)

        elif ch in ")}]":
            if stack.is_empty():
                return False

            if stack.pop() != pairs[ch]:
                return False

    return stack.is_empty()
