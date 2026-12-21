from BinarySearchTree.LC_653.Binary_Search_Inorder.code import Solution, TreeNode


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
    result = sol.findTarget(root, k)

    status = "PASS" if result == expected else "FAIL"
    print(f"{status}: findTarget({values}, {k})")
    print(f"  Expected: {expected}")
    print(f"  Got:      {result}")
    print()


print("=== findTarget approach ===\n")
run_test([4, 2, 6, 1, 3, 5, 7], 6, True)
run_test([4, 2, 6, 1, 3, 5, 7], 100, False)
