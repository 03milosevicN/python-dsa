class Stack:

    def __init__(self, core: list):
        if core is None:
            self.core = []
        else:
            self.core = core
        self.core = core


    def push(self, item):
        self.core.append(item)

    def pop(self):
        self.core.pop()

    def peek(self):
        return self.core[len(self.core)-1]

    def size(self):
        return len(self.core)

    def is_empty(self):
        return len(self.core) == 0