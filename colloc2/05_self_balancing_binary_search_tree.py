class Node:
    def __init__(self, value):
        self.height = 1
        self.key = value
        self.left = None
        self.right = None
        
class AVL_tree:
    def __init__(self):
        self.root = None
    
    
    def height(self, node):
        if not node:
            return 0
        return node.height
    
    
    def balance(self, node):
        if not node:
            return 0
        return self.left(node.height) - self.right(node.height)
    
    def right_rotate(self, b):
        a = b.left
        B = a.right
        a.right = b
        b.left = B
        b.height = 1 + max(self.height(b.left), self.height(b.right))
        a.height = 1 + max(self.height(a.left), self.height(a.right))
        
        return a
    
    
    def left_rotate(self, a):
            b = a.right
            B = b.left
            b.left = a
            a.right = B
            a.height = 1 + max(self.height(a.left), self.height(a.right))
            b.height = 1 + max(self.height(b.left), self.height(b.right))
            
            return a
    
    
    def big_right_rotate(self, a):
        a.left = self.left_rotate(a.left)
        return self.right_rotate(a)
    
    
    def big_left_rotate(self, a):
        a.right = self.right_rotate(a.right)
        return self.left_rotate(a)
    
    
    def _search(self, root, value):
        if not root:
            return root
        if root.value == value:
            return root
        if root.value < value:
            return self._search(root.left, value)
        else:
            return self._search(root.right, value)
        
        
    def search(self, value):
        return self._search(self.root, value)