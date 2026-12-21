from BinarySearchTree.LC_230.code import Solution, TreeNode


def build_tree(values):
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    from collections import deque
    q = deque([root])
    idx = 1
    while q and idx < len(values):
        node = q.popleft()
        if values[idx] is not None:
            node.left = TreeNode(values[idx])
            q.append(node.left)
        idx += 1
        if idx < len(values) and values[idx] is not None:
            node.right = TreeNode(values[idx])
            q.append(node.right)
        idx += 1
    return root


def run_test(values, k, expected):
    root = build_tree(values)
    sol = Solution()
    result = sol.kthSmallest(root, k)

    status = "PASS" if result == expected else "FAIL"
    print(f"{status}: kthSmallest({values}, {k}) -> {result}")
    print(f"  Expected: {expected}")
    print()


print("=== LC 230: K-th Smallest Element in a BST ===\n")
run_test([3, 1, 4, None, 2], 1, 1)
run_test([3, 1, 4, None, 2], 4, 4)
run_test([5, 3, 6, 2, 4], 2, 3)
run_test([5, 3, 6, 2, 4], 4, 5)
