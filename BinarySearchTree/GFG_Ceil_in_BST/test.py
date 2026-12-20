from BinarySearchTree.GFG_Ceil_in_BST.code import Solution, TreeNode


def build_tree(values):
    if not values:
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


def run_test(values, x, expected):
    root = build_tree(values)
    sol = Solution()
    r = sol.findceil(root, x)

    status = "PASS" if r == expected else "FAIL"
    print(f"{status}: findceil({values}, {x}) -> {r} (expected {expected})")
    print()


print("=== GFG: Ceil in BST ===\n")
run_test([10, 5, 15, 2, 7, 12, 20], 8, 10)
run_test([10, 5, 15, 2, 7, 12, 20], 6, 7)
run_test([10, 5, 15, 2, 7, 12, 20], 11, 12)
run_test([10, 5, 15, 2, 7, 12, 20], 5, 5)
run_test([10, 5, 15, 2, 7, 12, 20], 21, -1)
run_test([], 5, -1)
