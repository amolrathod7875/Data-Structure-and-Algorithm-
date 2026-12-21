# LC 230 K-th Smallest Element in a BST

Given the root of a binary search tree and an integer `k`, return the `k`-th smallest value in the tree. If `k` is larger than the number of nodes, return `None`.

## Problem Statement

You are given the root of a binary search tree `root` and an integer `k`. Write a function `kthSmallest(root, k)` that returns the `k`-th smallest element of the tree, or `None` if `k` exceeds the number of nodes.

A **binary tree node** is defined as:

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

## Theory

An in-order traversal of a BST visits nodes in sorted order. Counting nodes during the in-order traversal, the `k`-th visited node is the `k`-th smallest element.

## Algorithm

1. Traverse the tree in-order, incrementing a counter at each node.
2. When the counter reaches `k`, record the node's value and stop.
3. Return the recorded value, or `None` if the traversal finishes first.

## Complexity Analysis

| Aspect | Complexity |
|--------|------------|
| Time   | **O(N)** – visits at most k nodes in the worst case (O(N) if k > N) |
| Space  | **O(H)** – recursion stack depth equal to the tree height |

## Implementation

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def kthSmallest(self, root, k):
        self.count = 0
        self.ans = None

        def inorder(node):
            if node is None or self.ans is not None:
                return
            inorder(node.left)
            self.count += 1
            if self.count == k:
                self.ans = node.val
                return
            inorder(node.right)
        inorder(root)
        return self.ans
```

## Examples

### Example 1
```
Input: root = [3,1,4,null,2], k = 1
Output: 1
```

### Example 2
```
Input: root = [3,1,4,null,2], k = 4
Output: 4
```

## Running the Tests

Run tests from the repository root:

```bash
PYTHONPATH=. python BinarySearchTree/LC_230/test.py
```

Expected output:

```
=== LC 230: K-th Smallest Element in a BST ===

PASS: kthSmallest([3, 1, 4, None, 2], 1) -> 1
  Expected: 1

PASS: kthSmallest([3, 1, 4, None, 2], 4) -> 4
  Expected: 4

PASS: kthSmallest([5, 3, 6, 2, 4], 2) -> 3
  Expected: 3

PASS: kthSmallest([5, 3, 6, 2, 4], 4) -> 5
  Expected: 5

All LC_230 tests passed.
```

## File Structure

```
BinarySearchTree/
└── LC_230/
    ├── code.py    # TreeNode and Solution implementation
    ├── test.py    # Unit tests
    └── README.md  # Documentation
```
