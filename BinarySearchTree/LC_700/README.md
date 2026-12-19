# LC 700 Search a Binary Tree

Given the root of a binary tree and a value `val`, return the node in the tree whose value equals `val`, or `null` if no such node exists.

## Problem Statement

You are given the root of a binary tree `root` and an integer `val`. Write a function `searchBST(root, val)` that returns the node with value `val`, or `None` if no node with that value exists.

A **binary tree node** is defined as:

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

## Theory

Although named "searchBST", the tree is not necessarily a binary search tree - the nodes are only a binary tree. Each node has at most two children (left and right), so a value can be located by following one path down the tree, comparing at each node.

## Algorithm

1. Start at the root.
2. If the current node is `None`, return `None`.
3. If the current node's value equals `val`, return the node.
4. If `val` is greater than the current node's value, move to the right child.
5. Otherwise move to the left child.
6. Repeat until the node is found or the traversal ends.

## Complexity Analysis

| Aspect | Complexity |
|--------|------------|
| Time   | **O(h)** – where h is the height of the tree (O(N) in the worst case) |
| Space  | **O(1)** – only a single traversal pointer is used |

## Implementation

```python
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def searchBST(self, root, val):

        while root is not None:

            if root.val == val:
                return root

            elif val > root.val:
                root = root.right

            else:
                root = root.left

        return None
```

## Examples

### Example 1
```
Input: root = [5,4,8,null,null,7,9], val = 7
Output: the node with value 7
```

### Example 2
```
Input: root = [5,4,8,null,null,7,9], val = 11
Output: null
```

## Running the Tests

Run tests from the repository root:

```bash
PYTHONPATH=. python BinarySearchTree/LC_700/test.py
```

Expected output:

```
=== LC 700: Search a Binary Tree ===

PASS: searchBST([5, 4, 8, None, None, 7, 9], 7)
  Expected: found
  Got:      found

PASS: searchBST([5, 4, 8, None, None, 7, 9], 11)
  Expected: not found
  Got:      not found

PASS: searchBST([], 1)
  Expected: not found
  Got:      not found

All LC_700 tests passed.
```

## File Structure

```
BinarySearchTree/
└── LC_700/
    ├── code.py    # TreeNode and Solution implementation
    ├── test.py    # Unit tests
    └── README.md  # Documentation
```
