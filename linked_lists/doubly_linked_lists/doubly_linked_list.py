class DLLNode:
    def __init__(self, val):
        self.val = val
        self.next: DLLNode | None = None
        self.prev: DLLNode | None = None

class DoublyLinkedList:
    def __init__(self):
        self.head: DLLNode | None = None

    def insert(self, pos, val):
        new_node = DLLNode(val)
        # 1) -> empty list:
        if not self.head:
            self.head = new_node
            return
        # 2) -> prepend(pos -> 0):
        if pos <= 0:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
            return
        # 3) at random, in-scope pos:
        curr = self.head
        count  = 0
        while curr.next and count < pos - 1:
            curr = curr.next
            count += 1
        new_node.next = curr.next
        new_node.prev = curr
        if curr.next:
            curr.next.prev = new_node
        curr.next = new_node

    def remove(self, pos):
        # 1) empty list
        if not self.head:
            return
        # 2) 1st node
        if pos == 0:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            return
        # 3) random, in-scope node
        curr = self.head
        count = 0
        while curr and count < pos:
            curr = curr.next
            count += 1
        if not curr:
            return
        if curr.next:
            curr.next.prev = curr.prev
        if curr.prev:
            curr.prev.next = curr.next
            
    def traverse(self):
        curr = self.head
        while curr is not None:
            print(curr.val, end=" -> ")
            curr = curr.next
        print("None")

    def is_empty(self) -> bool:
        return self.head is None