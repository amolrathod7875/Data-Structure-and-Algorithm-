# Tree Node
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None

class Solution:
    def binaryTreeToBST(self, root):
        arr = []
        def inorder(node):
            if not node:
                return
            inorder(node.left)
            arr.append(node.data)
            inorder(node.right)
        inorder(root)
        arr.sort()
        i = 0
        def build(node):
            nonlocal i
            if not node:
                return
            build(node.left)

            node.data = arr[i]
            i += 1

            build(node.right)
        build(root)

        return root
