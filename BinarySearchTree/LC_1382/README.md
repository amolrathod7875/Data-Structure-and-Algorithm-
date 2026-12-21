# LC 1382 Balance a Binary Search Tree

Given the root of a binary search tree, return a new binary search tree with the same values such that the tree is height-balanced (the depth of the two subtrees of every node never differs by more than one).

## Problem Statement

You are given the root of a binary search tree `root`. Write a function `balanceBST(root)` that returns the root of a height-balanced BST containing the same values.

A **binary tree node** is defined as:

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

## Theory

An in-order traversal of a BST yields the values in sorted order. Building a balanced BST from a sorted array picks the middle element as root, the left half as the left subtree, and the right half as the right subtree. This guarantees the tree is height-balanced.

## Algorithm

1. Traverse the tree in-order and collect all node values into a sorted list.
2. Recursively build a balanced BST from the sorted list: the middle element becomes the root, values before it form the left subtree, values after it form the right subtree.
3. Return the new root.

## Complexity Analysis

| Aspect | Complexity |
|--------|------------|
| Time   | **O(N)** – in-order traversal plus one recursive build |
| Space  | **O(H)** – recursion stack depth (H is the tree height) |

## Implementation

```python
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def balanceBST(self, root: TreeNode | None) -> TreeNode | None:
        arr = []

        def inorder(node):
            if not node:
                return
            inorder(node.left)
            arr.append(node.val)
            inorder(node.right)

        inorder(root)

        def build(left, right):
            if left > right:
                return None
            mid = (left + right) // 2
            node = TreeNode(arr[mid])

            node.left = build(left, mid - 1)
            node.right = build(mid + 1, right)

            return node

        return build(0, len(arr) - 1)
```

## Examples

### Example 1
```
Input: root = [4,2,6,1,3]
Output: the balanced BST has in-order traversal [1, 2, 3, 4, 6]
```

## Running the Tests

Run tests from the repository root:

```bash
PYTHONPATH=. python BinarySearchTree/LC_1382/test.py
```

Expected output:

```
=== LC 1382: Balance a Binary Search Tree ===

PASS: balanceBST([4, 2, 6, 1, 3])
  Expected inorder: [1, 2, 3, 4, 6]
  Got inorder:      [1, 2, 3, 4, 6]
  Height: 3
```

## File Structure

```
BinarySearchTree/
└── LC_1382/
    ├── code.py    # TreeNode and Solution implementation
    ├── test.py    # Unit tests
    └── README.md  # Documentation
```
