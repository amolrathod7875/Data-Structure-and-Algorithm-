class Node :
    def __init__(self, data):
        self.data = data 
        self.left = None 
        self.right = None 

class Solution:
    def sum(self, root, k):
        arr = []

        def inorder(node):
            if not node:
                return

            inorder(node.left)
            arr.append(node.data)
            inorder(node.right)

        inorder(root)

        sum_ = 0

        for i in range(min(k, len(arr))):
            sum_ += arr[i]

        return sum_
