from BinarySearchTree.LC_700.code import Solution, TreeNode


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


def run_test(values, val, expected):
    root = build_tree(values)
    sol = Solution()
    result = sol.searchBST(root, val)

    status = "PASS" if (result is not None) == expected else "FAIL"
    print(f"{status}: searchBST({values}, {val})")
    print(f"  Expected: {'found' if expected else 'not found'}")
    print(f"  Got:      {'found' if result is not None else 'not found'}")
    print()


print("=== LC 700: Search a Binary Tree ===\n")
run_test([5, 4, 8, None, None, 7, 9], 7, True)
run_test([5, 4, 8, None, None, 7, 9], 11, False)
run_test([], 1, False)
