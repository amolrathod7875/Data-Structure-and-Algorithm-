from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        arr = []

        def inorder(node):
            if node is None:
                return

            inorder(node.left)
            arr.append(node.val)
            inorder(node.right)

        inorder(root)

        left = 0
        right = len(arr) - 1
        while left < right:
            total = arr[left] + arr[right]

            if total == k:
                return True
            elif total < k:
                left += 1
            else:
                right -= 1

        return False
