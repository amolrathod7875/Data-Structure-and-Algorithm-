# LC 2476 Closest Binary Search Tree Nodes

Given the root of a binary search tree and a list of queries, return for each query `x` the pair `[floor, ceil]` where `floor` is the largest value in the tree that is less than or equal to `x` (or `-1` if none exists) and `ceil` is the smallest value that is greater than or equal to `x` (or `-1` if none exists).

## Problem Statement

You are given the root of a binary search tree `root` and a list of integers `queries`. For each `x` in `queries`, find the floor and ceil of `x` among the values in the tree. Return a list of `[floor, ceil]` pairs.

A **binary tree node** is defined as:

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

## Theory

An in-order traversal of a BST yields its values in sorted order. For each query `x`, binary search the sorted value array: the floor is the last value `<= x`, and the ceil is the first value `>= x`.

## Algorithm

1. Traverse the tree in-order to collect all node values into a sorted list.
2. For each query `x`, binary search the list:
   - If `arr[mid] == x`, both floor and ceil are `x`.
   - If `arr[mid] < x`, update floor and move right.
   - Otherwise update ceil and move left.
3. Append `[floor, ceil]` to the result.

## Complexity Analysis

| Aspect | Complexity |
|--------|------------|
| Time   | **O(N + Q log N)** – one in-order traversal plus a binary search per query |
| Space  | **O(N)** – the sorted value list |

## Implementation

```python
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
```

## Examples

### Example 1
```
Input: root = [4,2,5,1,3], queries = [3, 6, 0]
Output: [[3, 3], [5, -1], [-1, 1]]
```

## Running the Tests

Run tests from the repository root:

```bash
PYTHONPATH=. python BinarySearchTree/LC_2476/test.py
```

Expected output:

```
=== LC 2476: Closest Binary Search Tree Nodes ===

PASS: closestNodes([4, 2, 5, 1, 3], [3, 6, 0])
  Expected: [[3, 3], [5, -1], [-1, 1]]
  Got:      [[3, 3], [5, -1], [-1, 1]]

All LC_2476 tests passed.
```

## File Structure

```
BinarySearchTree/
└── LC_2476/
    ├── code.py    # TreeNode and Solution implementation
    ├── test.py    # Unit tests
    └── README.md  # Documentation
```
