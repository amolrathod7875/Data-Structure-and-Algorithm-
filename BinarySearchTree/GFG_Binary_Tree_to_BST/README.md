# GFG: Binary Tree to BST

## Problem

Given the root of a binary tree, convert it into a binary search tree (BST). The tree must contain the same values, and its in-order traversal must yield the values in sorted order.

## Approaches

- In-order traversal to collect values, sort them, then refill the tree in in-order: O(N log N) time, O(N) space

## Complexity

O(N log N) time, O(N) space.

## Run Tests

```bash
cd "BinarySearchTree/GFG_Binary_Tree_to_BST" && python test.py
```
