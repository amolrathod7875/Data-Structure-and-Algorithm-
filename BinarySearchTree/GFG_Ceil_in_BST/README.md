# GFG: Ceil in BST

## Problem

Given a binary search tree and a number `x`, find the smallest value in the tree that is greater than or equal to `x`. Return `-1` if no such value exists.

## Approaches

- Iterative traversal: O(h) time, O(1) space

## Complexity

Binary: O(h) time, O(1) space.

```mermaid
flowchart TD
    A["Input"] --> B["Start at root"]
    B --> C{"root is None?"}
    C -->|Yes| D["Return ceil (-1)"]
    C -->|No| E{"root.data == x?"}
    E -->|Yes| F["Return root.data"]
    E -->|No| G{"x > root.data?"}
    G -->|Yes| H["Go right"]
    G -->|No| I["ceil = root.data, go left"]
    H --> B
    I --> B
    D --> J["Return ceil"]
```

## Run Tests

```bash
PYTHONPATH=. python BinarySearchTree/GFG_Ceil_in_BST/test.py
```
