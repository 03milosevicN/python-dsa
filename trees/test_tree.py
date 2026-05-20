from tree import TreeNode, preOrder, inOrder, postOrder

root = TreeNode('R')
nodeA = TreeNode('A')
nodeB = TreeNode('B')
nodeC = TreeNode('C')
nodeD = TreeNode('D')
nodeE = TreeNode('E')
nodeF = TreeNode('F')    
nodeG = TreeNode('G')

root.left = nodeA
root.right = nodeB

nodeA.left = nodeC
nodeA.right = nodeD

nodeB.left = nodeE
nodeB.right = nodeF

nodeF.left = nodeG

def test_tree():
    print("root.right.left.data: ", root.right.left.data) # type: ignore
    
print("In order: ")
inOrder(root)
print("\n")

print("Pre order:")
preOrder(root)
print("\n")

print("Post order:")
postOrder(root)
print("\n")