# Definition for a binary search tree node.
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class Solution:
    def findceil(self, rooot, x):
        ceil = -1
        while rooot is not None:
            if rooot.data == x:
                return rooot.data
            if x > rooot.data:
                rooot = rooot.right
            else:
                ceil = rooot.data
                rooot = rooot.left
        return ceil
