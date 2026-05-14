class Queue:
    def __init__(self):
        self.base = [] 

    def enqueue(self, val):
        self.base.append(val)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Cannot dequeue from empty queue.")
        return self.base.pop(0)

    def size(self):
        return len(self.base)

    def is_empty(self):
        return len(self.base) == 0