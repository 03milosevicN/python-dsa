from typing import Any

class TreeNode:

    def __init__(self, data):
        self.data: Any = data
        self.height = 0
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None


    def is_leaf(self):
        return self.left is None and self.right is None


    def search(self, val):
        if self.data == val:
            print(f"found value: {val}")
            return val
        left_result = self.left.search(val) if self.left else None
        if left_result:
            print(f"found value (left): {val}")
            return left_result
        print(f"found value (right): {val}")
        return self.right.search(val) if self.right else None
    

    def preOrder(self):
        print(self.data, end=", ")
        if self.left:
            self.left.preOrder()
        if self.right:
            self.right.preOrder()

    def inOrder(self):
        if self.left:
            self.left.inOrder()    
        print (self.data, end=", ")
        if self.right:
            self.right.inOrder()

    def postOrder(self):
        if self.left:
            self.left.postOrder()
        if self.right:
            self.right.postOrder()
        print(self.data, end=", ")