from tree import TreeNode

class AVLTree:
    
    def __init__(self):
        self._root = None


    def get_root(self) -> TreeNode | None:
        return self._root
    
    def height(self, node: TreeNode | None) -> int:
        if node is not None:
            return node.height
        return -1
    
    def update_height(self, node: TreeNode | None) -> None:
        node.height = max([self.height(node.left), self.height(node.right)]) + 1 # type: ignore
        

    def balance_factor(self, node: TreeNode | None) -> int:
        if node is None:
            return 0
        """(left_subtree).height - (right_subtree).height"""
        return self.height(node.left) - self.height(node.right)


    def right_rotate(self, node: TreeNode | None) -> TreeNode | None:
        child = node.left # type: ignore
        grand_child = child.right # type: ignore
        child.right = node # type: ignore
        node.left = grand_child # type: ignore
        self.update_height(node)
        self.update_height(child)
        return child
    
    def left_rotate(self, node: TreeNode | None) -> TreeNode | None:
        child = node.left # type: ignore
        grand_child = child.left # type: ignore
        child.left = node # type: ignore
        node.right = grand_child # type: ignore
        self.update_height(node)
        self.update_height(child)
        return child
    
    def rotate_util(self, node: TreeNode | None) -> TreeNode | None:
        balance_factor = self.balance_factor(node)
        # L-leaning
        if balance_factor > 1:
            if self.balance_factor(node.left) >= 0: # type: ignore
                # R-rotation
                return self.right_rotate(node)
            else:
                # LR-rotation
                node.left = self.left_rotate(node.left) # type: ignore
                return self.right_rotate(node)
        # R-leaning
        elif balance_factor < -1:
            if self.balance_factor(node.right) <= 0: # type: ignore
                # L-rotation
                return self.left_rotate(node)
            else:
                # RL-rotation
                node.right = self.right_rotate(node.right) # type: ignore
                return self.left_rotate(node)
        # Tree is balanced
        return node

    

    def insert(self, val):
        self._root = self.insert_helper(self._root, val)

    def insert_helper(self, node: TreeNode | None, val: int) -> TreeNode:
        if node is None:
            return TreeNode(val)
        
        if val < node.data:
            node.left = self.insert_helper(node.left, val)
        elif val > node.data:
            node.right = self.insert_helper(node.right, val)
        else:
            return node
        
        self.update_height(node)
        return self.rotate_util(node) # type: ignore
    
    
    def remove(self, val: int):
        self._root = self.remove_util(self._root, val)

    def remove_util(self, node: TreeNode | None, val: int) -> TreeNode | None:
        if node is None:
            return None
        
        if val < node.data:
            node.left = self.remove_util(node.left, val)
        elif val > node.data:
            node.right = self.remove_util(node.right, val)
        else:
            if node.left is None or node.right is None:
                child = node.left or node.right
                # Number of child nodes = 0, delete node directly and return
                if child is None:
                    return None
                # Number of child nodes = 1, delete node directly
                else:
                    node = child
            else:
                # Number of child nodes = 2, delete the next node in inorder traversal and replace current node with it
                temp = node.right
                while temp.left is not None:
                    temp = temp.left
                node.right = self.remove_util(node.right, temp.data)
                node.data = temp.data
        # Update node height
        self.update_height(node)

        # 2. Perform rotation operation to restore balance to this subtree
        return self.rotate(node) # type: ignore
