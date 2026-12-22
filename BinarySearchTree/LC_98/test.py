from BinarySearchTree.LC_98.code import Solution, TreeNode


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


def run_test(values, expected):
    root = build_tree(values)
    sol = Solution()
    result = sol.isValidBST(root)

    status = "PASS" if result == expected else "FAIL"
    print(f"{status}: isValidBST({values}) -> {result}")
    print(f"  Expected: {expected}")
    print()


print("=== LC 98: Validate Binary Search Tree ===\n")
run_test([2, 1, 3], True)
run_test([5, 1, 4, None, None, 3, 6], False)
run_test([1], True)
run_test([], True)
