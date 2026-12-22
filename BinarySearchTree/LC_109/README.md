# LC 109 Sorted List to BST

Given the head of a singly linked list containing sorted values, return a binary search tree (BST) built from the list. The tree's in-order traversal must yield the list values in order.

## Approaches

- In-order construction: consume the sorted list in order while recursively building the tree: O(N) time, O(log N) recursion stack space

## Complexity

O(N) time, O(log N) space.

## Run Tests

```bash
PYTHONPATH=. python BinarySearchTree/LC_109/test.py
```
