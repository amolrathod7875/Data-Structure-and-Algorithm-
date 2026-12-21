class TreeNode:
    def __init__(self, val=0, left = None, right = None):
        self.val = val 
        self.left = left 
        self.right = right 

class Solution:
    def kthSmallest(self, root, k):
        self.count = 0 
        self.ans = None 

        def inorder(node):
            if node is None or self.ans is not None:
                return
            inorder(node.left)
            self.count += 1
            if self.count == k:
                self.ans = node.val
                return
            inorder(node.right)
        inorder(root)
        return self.ans
