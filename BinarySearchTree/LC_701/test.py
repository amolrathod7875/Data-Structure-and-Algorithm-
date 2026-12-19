from BinarySearchTree.LC_701.code import Solution, TreeNode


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


def inorder_values(root):
    values = []
    def dfs(node):
        if node is None:
            return
        dfs(node.left)
        values.append(node.val)
        dfs(node.right)
    dfs(root)
    return values


def run_test(values, val, expected):
    root = build_tree(values)
    sol = Solution()
    result = sol.insertIntoBST(root, val)

    status = "PASS" if inorder_values(result) == expected else "FAIL"
    print(f"{status}: insertIntoBST({values}, {val})")
    print(f"  Expected: {expected}")
    print(f"  Got:      {inorder_values(result)}")
    print()


print("=== LC 701: Insert into a Binary Search Tree ===\n")
run_test([2, 1, 3], 5, [1, 2, 3, 5])
run_test([2, 1, 3], 0, [0, 1, 2, 3])
