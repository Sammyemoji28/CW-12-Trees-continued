
class Node():
    def __init__(self, val):
        self.value = val
        self.leftC = None
        self.rightC = None
    def insertNode(self, root, val):
        if root == None:
            return Node(val)
        if val < root.value:
            root.leftC = self.insertNode(root.leftC, val)
        else:
            root.rightC = self.insertNode(root.rightC, val)
        return root
    def inorder(self, node):
        if node:
            self.inorder(node.leftC)
            print(f"This node's value is {node.value}")
            self.inorder(node.rightC)

tree = Node(50)
tree.insertNode(tree, 30)
tree.insertNode(tree, 40)
tree.insertNode(tree, 20)
tree.insertNode(tree, 70)
tree.insertNode(tree, 10)
tree.inorder(tree)