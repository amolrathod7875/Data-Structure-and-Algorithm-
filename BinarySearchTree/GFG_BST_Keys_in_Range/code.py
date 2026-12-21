# Structure of BST Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

class Solution:
    def nodesInRange(self, root, low, high):
        arr = []
        def inorder(node):
            if not node:
                return
            inorder(node.left)
            arr.append(node.data)
            inorder(node.right)
        inorder(root)

        ans = []
        for i in range(len(arr)):
            if arr[i] >= low and arr[i] <= high:
                ans.append(arr[i])
        return ans
