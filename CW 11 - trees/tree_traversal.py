
class Node():
    def __init__(self, val):
        self.value = val
        self.leftC = None
        self.rightC = None

    def preorder(self, node):
        if node:
            print(f"The node's value is {node.value}")
            self.preorder(node.leftC)
            self.preorder(node.rightC)

    def inorder(self, node):
        if node:
            self.inorder(node.leftC)
            print(f"The node's value is {node.value}")
            self.inorder(node.rightC)
    
    def postorder(self, node):
        if node:
            self.postorder(node.leftC)
            self.postorder(node.rightC)
            print(f"The node's value is {node.value}")

tree = Node(10)
tree.leftC = Node(6)
tree.rightC = Node(15)
tree.leftC.leftC = Node(4)
tree.leftC.rightC = Node(8)
print("\n------ Preorder ------\n")
tree.preorder(tree)
print("\n------ Inorder ------\n")
tree.inorder(tree)
print("\n------ Postorder ------\n")
tree.postorder(tree)