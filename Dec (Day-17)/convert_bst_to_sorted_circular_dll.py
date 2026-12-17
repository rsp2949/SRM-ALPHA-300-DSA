class Solution:
    def treeToDoublyList(self, root):
        if root is None:
            return None
        self.first = None
        self.previous = None
        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            if self.previous is None:
                self.first = node
            else:
                self.previous.right = node
                node.left = self.previous
            self.previous = node
            inorder(node.right)
        inorder(root)
        self.first.left = self.previous
        self.previous.right = self.first
        return self.first
