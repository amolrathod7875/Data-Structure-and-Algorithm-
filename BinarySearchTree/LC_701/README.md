# LC 701 Insert into a Binary Search Tree

Given the root of a binary search tree and a value `val`, insert `val` into the tree following the BST property, and return the (possibly new) root.

## Problem Statement

You are given the root of a binary search tree `root` and an integer `val`. Write a function `insertIntoBST(root, val)` that inserts `val` into the tree and returns the root. The tree remains a valid binary search tree after insertion.

A **binary tree node** is defined as:

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

## Theory

In a BST, for every node: all values in the left subtree are smaller than the node's value, and all values in the right subtree are larger. Insertion follows the same ordering: if `val < root.val`, recurse into the left subtree; otherwise recurse into the right subtree. The search for the insertion point ends at a `None` child, which becomes the parent of the new node. If the tree is empty, the new node becomes the root.

## Algorithm

1. If the current node is `None`, return a new `TreeNode(val)`.
2. If `val < root.val`, recursively insert into `root.left`.
3. Otherwise, recursively insert into `root.right`.
4. Return the root (the root never changes unless the tree was empty).

## Complexity Analysis

| Aspect | Complexity |
|--------|------------|
| Time   | **O(h)** – where h is the height of the tree (O(log n) for a balanced tree, O(N) in the worst case) |
| Space  | **O(h)** – recursion stack depth equal to the height of the tree |

## Implementation

```python
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def insertIntoBST(self, root, val):

        if root is None:
            return TreeNode(val)

        if val < root.val:
            root.left = self.insertIntoBST(root.left, val)
        else:
            root.right = self.insertIntoBST(root.right, val)

        return root
```

## Examples

### Example 1
```
Input: root = [2,1,3], val = 5
Output: [1,2,3,5]
```

### Example 2
```
Input: root = [2,1,3], val = 0
Output: [0,1,2,3]
```

## Running the Tests

Run tests from the repository root:

```bash
PYTHONPATH=. python BinarySearchTree/LC_701/test.py
```

Expected output:

```
=== LC 701: Insert into a Binary Search Tree ===

PASS: insertIntoBST([2, 1, 3], 5)
  Expected: [1, 2, 3, 5]
  Got:      [1, 2, 3, 5]

PASS: insertIntoBST([2, 1, 3], 0)
  Expected: [0, 1, 2, 3]
  Got:      [0, 1, 2, 3]

All LC_701 tests passed.
```

## File Structure

```
BinarySearchTree/
└── LC_701/
    ├── code.py    # TreeNode and Solution implementation
    ├── test.py    # Unit tests
    └── README.md  # Documentation
```
