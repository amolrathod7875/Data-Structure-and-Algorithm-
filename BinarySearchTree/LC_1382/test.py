from BinarySearchTree.LC_1382.code import Solution, TreeNode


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


def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))


def run_test(values, expected_inorder):
    root = build_tree(values)
    sol = Solution()
    balanced = sol.balanceBST(root)

    status = "PASS" if inorder_values(balanced) == expected_inorder else "FAIL"
    print(f"{status}: balanceBST({values})")
    print(f"  Expected inorder: {expected_inorder}")
    print(f"  Got inorder:      {inorder_values(balanced)}")
    print(f"  Height: {height(balanced)}")
    print()


print("=== LC 1382: Balance a Binary Search Tree ===\n")
run_test([4, 2, 6, 1, 3], [1, 2, 3, 4, 6])
