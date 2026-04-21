class BinaryTree:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

    def insert(self, value):
        if value < self.value:
            if self.left is None:
                self.left = BinaryTree(value)
            else:
                self.left.insert(value)
        else:
            if self.right is None:
                self.right = BinaryTree(value)
            else:
                self.right.insert(value)

    def inorder(self):
        if self.left is not None:
            self.left.inorder()
        print(self.value, end=' ')
        if self.right is not None:
            self.right.inorder()

    def preorder(self):
        print(self.value, end=' ')
        if self.left is not None:
            self.left.preorder()
        if self.right is not None:
            self.right.preorder()

    def postorder(self):
        if self.left is not None:
            self.left.postorder()
        if self.right is not None:
            self.right.postorder()
        print(self.value, end=' ')

    def search(self, value):
        if value == self.value:
            return True
        elif value < self.value:
            if self.left is not None:
                return self.left.search(value)
            else:
                return False
        else:
            if self.right is not None:
                return self.right.search(value)
            else:
                return False

    def min_value(self):
        current = self
        while current.left is not None:
            current = current.left
        return current.value

    def max_value(self):
        current = self
        while current.right is not None:
            current = current.right
        return current.value

    def height(self):
        if self.left is None and self.right is None:
            return 1
        elif self.left is None:
            return 1 + self.right.height()
        elif self.right is None:
            return 1 + self.left.height()
        else:
            return 1 + max(self.left.height(), self.right.height())

    def delete(self, value):
        if self.value == value:
            if self.left is None and self.right is None:
                return None
            elif self.left is None:
                return self.right
            elif self.right is None:
                return self.left
            else:
                min_val = self.right.min_value()
                self.value = min_val
                self.right = self.right.delete(min_val)
                return self
        elif value < self.value:
            if self.left is not None:
                self.left = self.left.delete(value)
            return self
        else:
            if self.right is not None:
                self.right = self.right.delete(value)
            return self

tree = BinaryTree(8)
tree.insert(3)
tree.insert(10)
tree.insert(1)
tree.insert(6)
tree.insert(14)
tree.insert(4)
tree.insert(7)
tree.insert(13)

print("Inorder traversal: ")
tree.inorder()
print("\nPreorder traversal: ")
tree.preorder()
print("\nPostorder traversal: ")
tree.postorder()

print("\nSearch for 10: ")
print(tree.search(10))
print("Search for 15: ")
print(tree.search(15))

print("\nMin value: ")
print(tree.min_value())
print("Max value: ")
print(tree.max_value())

print("\nHeight of the tree: ")
print(tree.height())

tree.delete(6)
print("\nInorder traversal after deletion: ")
tree.inorder()