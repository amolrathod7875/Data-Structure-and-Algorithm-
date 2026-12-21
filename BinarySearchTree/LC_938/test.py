from BinarySearchTree.LC_938.code import Solution, TreeNode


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


def run_test(values, low, high, expected):
    root = build_tree(values)
    sol = Solution()
    result = sol.rangeSumBST(root, low, high)

    status = "PASS" if result == expected else "FAIL"
    print(f"{status}: rangeSumBST({values}, {low}, {high}) -> {result}")
    print(f"  Expected: {expected}")
    print()


print("=== LC 938: Range Sum of BST ===\n")
run_test([10, 5, 15, 3, 7, 12, 18], 7, 15, 44)
run_test([10, 5, 15, 3, 7, 12, 18], 0, 20, 70)
run_test([10, 5, 15, 3, 7, 12, 18], 17, 20, 18)
