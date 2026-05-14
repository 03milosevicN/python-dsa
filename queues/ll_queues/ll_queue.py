from linked_lists.singly_linked_lists.singly_linked_list import Node

class LLQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def enqueue(self, val):
        new_node = Node(val)
        if self.tail is None:
            self.head = self.tail = new_node
            self.length += 1
            return
        self.tail.next = new_node
        self.tail = new_node
        self.length += 1


    def dequeue(self):
        if self.is_empty():
            raise IndexError("Cannot dequeue from empty queue.")
        curr = self.head
        self.head = curr.next
        self.length -= 1
        if self.head is None:
            self.tail = None

    def size(self):
        return self.length

    def is_empty(self):
        return self.size == 0