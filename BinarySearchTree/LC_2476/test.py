from BinarySearchTree.LC_2476.code import Solution, TreeNode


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


def run_test(values, queries, expected):
    root = build_tree(values)
    sol = Solution()
    result = sol.closestNodes(root, queries)

    status = "PASS" if result == expected else "FAIL"
    print(f"{status}: closestNodes({values}, {queries})")
    print(f"  Expected: {expected}")
    print(f"  Got:      {result}")
    print()


print("=== LC 2476: Closest Binary Search Tree Nodes ===\n")
run_test([4, 2, 5, 1, 3], [3, 6, 0], [[3, 3], [5, -1], [-1, 1]])
