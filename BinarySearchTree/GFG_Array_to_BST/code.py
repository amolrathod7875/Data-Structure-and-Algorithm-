# Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

class Solution:
    def sortedArrayToBST(self, arr):
        def build(left, right):
            if left > right:
                return None

            mid = (left + right) // 2

            node = Node(arr[mid])

            node.left = build(left, mid - 1)
            node.right = build(mid + 1, right)

            return node

        return build(0, len(arr) - 1)
