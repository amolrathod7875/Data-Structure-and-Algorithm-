# Binary Search Tree - Basics

## Theory

A Binary Search Tree (BST) is a binary tree where each node satisfies the BST property:
for any node, all values in its **left** subtree are smaller than the node's value, and all
values in its **right** subtree are larger. This ordering lets search, insert, and delete
operations run in **O(h)** time, where h is the tree height (O(log n) for a balanced tree).

Each node stores:

- **data** - the value stored in the node
- **left** - reference to the left child (values smaller than `data`)
- **right** - reference to the right child (values larger than `data`)

### Visual Representation

```mermaid
graph TD
    root[5]
    root --> left[3]
    root --> right[8]
    left --> ll[1]
    left --> lr[4]
    right --> rl[7]
    right --> rr[9]
```

## Implementation

Files in this folder:

- **insertion.py** - builds a BST with an `insert(root, key)` function and prints the
  level-order (BFS) traversal of the resulting tree
- **search.py** - builds a BST and provides a `search(root, key)` function that returns
  whether the key is present

### Node Structure

```
root
├── data
├── left
│   ├── data
│   ├── left
│   └── right
└── right
    ├── data
    ├── left
    └── right
```

- `insert()` traverses the tree: go left while `curr.data > key`, go right while
  `curr.data < key`; attach the new node at the first missing spot. Duplicate keys are
  ignored (the root is returned unchanged).
- `search()` traverses the tree in the same direction as `insert()` and returns `True`
  as soon as the key is found; otherwise it walks to the end and returns `False`.

## Usage

```python
from BinarySearchTree.Basics.insertion import Node, insert

root = Node(2)
root.left = Node(1)
root.right = Node(3)

root = insert(root, 8)

from BinarySearchTree.Basics.search import search

print(search(root, 8))  # True
print(search(root, 10))  # False
```

Each file is also runnable directly:

```bash
python BinarySearchTree/Basics/insertion.py
python BinarySearchTree/Basics/search.py
```

## File Structure

```
BinarySearchTree/
└── Basics/
    ├── insertion.py   # Node + insert() + level-order demo
    ├── search.py      # Node + search()
    └── README.md      # This file
```
