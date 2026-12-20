# LC 2104 Sum of Subarray Ranges

Given an integer array `nums`, return the sum of all subarray ranges. The range of a subarray is the difference between the largest and smallest element in the subarray.

## Approaches

- Monotonic stacks: O(n) time, O(n) space

## Complexity

O(n) time, O(n) space.

```mermaid
flowchart TD
    A["Input"] --> B["Stack pass for minima"]
    B --> C["Stack pass for maxima"]
    C --> D["Return maxSum - minSum"]
```

## Run Tests

```bash
PYTHONPATH=. python Array/LC_2104/test.py
```
