# LC 653 Two Sum in BST

Given the root of a binary search tree and an integer `k`, return `True` if there exist two nodes in the tree whose values sum to `k`, and `False` otherwise.

## Approaches

- **Hash Method** - traverse in-order, storing visited values in a set; for each node check whether `k - node.val` was seen
- **Binary Search + Inorder** - collect all node values via in-order traversal (sorted), then use two pointers

## Complexity

| Approach | Time | Space |
|-----------|------|-------|
| Hash Method | O(N) | O(N) |
| Binary Search + Inorder | O(N) | O(N) |

## Run Tests

```bash
PYTHONPATH=. python BinarySearchTree/LC_653/Hash_Method/test.py
PYTHONPATH=. python BinarySearchTree/LC_653/Binary_Search_Inorder/test.py
```

## File Structure

```
BinarySearchTree/
└── LC_653/
    ├── README.md               # This file
    ├── Hash_Method/
    │   ├── code.py             # Solution using a seen set
    │   └── test.py             # Unit tests
    └── Binary_Search_Inorder/
        ├── code.py             # Solution using in-order + two pointers
        └── test.py             # Unit tests
```
