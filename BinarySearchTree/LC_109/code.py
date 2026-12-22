# Definition for a singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:
        n = 0
        temp = head
        while temp:
            n += 1
            temp = temp.next

        def build(left, right):
            nonlocal head

            if left > right:
                return None

            mid = (left + right) // 2

            left_subtree = build(left, mid - 1)
            node = TreeNode(head.val)
            head = head.next

            node.left = left_subtree
            node.right = build(mid + 1, right)

            return node

        return build(0, n - 1)
