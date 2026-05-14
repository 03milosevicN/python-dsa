class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def prepend(self, val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            return
        new_node.next = self.head
        self.head = new_node

    def insert(self, pos, val):
        new_node = Node(val)
        # If no head, insert at head
        if pos == 0:
            self.prepend(new_node.val)
            return
            pass
            new_node.next = self.head
            self.head = new_node
            return
        curr = self.head
        count = 0
        while curr is not None and count < pos - 1:
            curr = curr.next
            count += 1
        # If out of bounds
        if curr is None:
            raise IndexError("Index out of bounds.")
        new_node.next = curr.next
        curr.next = new_node

    def remove(self, pos):
        if self.head is None:
            raise IndexError("Cannot remove from an empty list.")
        if pos == 0:
            self.head = self.head.next
            return
        curr = self.head
        count = 0
        while curr is not None and count < pos - 1:
            curr = curr.next
            count += 1
        if curr is None or curr.next is None:
            raise IndexError("Position out of bounds.")
        target = curr.next
        curr.next = target.next
        target = None

    def traverse(self):
        curr = self.head
        while curr is not None:
            print(curr.val, end=" -> ")
            curr = curr.next
        print("None")

    def is_empty(self) -> bool:
        return self.head is None