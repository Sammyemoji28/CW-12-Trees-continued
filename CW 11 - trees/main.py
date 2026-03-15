
class Node():
    def __init__(self, val):
        self.value = val
        self.leftC = None
        self.rightC = None
    def display(self):
        print(f"The root node's value is {self.value}!")
        if self.leftC:
            print(f"The left child's value is {self.leftC.value}!")
            if self.leftC.leftC:
                print(f"The left child's left child's value is {self.leftC.leftC.value}")
            if self.leftC.rightC:
                print(f"The left child's right child's value is {self.leftC.rightC.value}")
        if self.rightC:
            print(f"The right child's value is {self.rightC.value}!")
            if self.rightC.leftC:
                print(f"The right child's left child's value is {self.rightC.leftC.value}")
            if self.rightC.rightC:
                print(f"The right child's right child's value is {self.rightC.rightC.value}")

rootNode = Node(100)
rootNode.leftC = Node(93)
rootNode.rightC = Node(87)
rootNode.display()
rootNode.leftC.leftC = Node(74)
rootNode.leftC.rightC = Node(81)
rootNode.rightC.leftC = Node(78)
rootNode.display()