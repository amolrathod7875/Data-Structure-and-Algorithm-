# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def closestNodes(self, root: TreeNode | None, queries: list[int]) -> list[list[int]]:
        arr = []
        def inorder(root):
            if root is None:
                return
            inorder(root.left)
            arr.append(root.val)
            inorder(root.right)

        inorder(root)

        ans = []
        for x in queries:
            low = 0
            high = len(arr) - 1
            floor = -1
            ceil = -1
            while low <= high:
                mid = (low + high) // 2

                if arr[mid] == x:
                    floor = ceil = arr[mid]
                    break
                elif arr[mid] < x:
                    floor = arr[mid]
                    low = mid + 1
                else:
                    ceil = arr[mid]
                    high = mid - 1
            ans.append([floor, ceil])
        return ans
