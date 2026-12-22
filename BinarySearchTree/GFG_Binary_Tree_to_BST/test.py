from code import Node, Solution


def build_tree(values):
    if not values:
        return None

    root = Node(values[0])
    from collections import deque
    q = deque([root])
    idx = 1
    while q and idx < len(values):
        node = q.popleft()
        if values[idx] is not None:
            node.left = Node(values[idx])
            q.append(node.left)
        idx += 1
        if idx < len(values) and values[idx] is not None:
            node.right = Node(values[idx])
            q.append(node.right)
        idx += 1
    return root


def inorder_values(root):
    values = []

    def dfs(node):
        if node is None:
            return
        dfs(node.left)
        values.append(node.data)
        dfs(node.right)

    dfs(root)
    return values


def run_test(values, expected):
    root = build_tree(values)
    sol = Solution()
    result = sol.binaryTreeToBST(root)

    status = "PASS" if inorder_values(result) == expected else "FAIL"
    print(f"{status}: binaryTreeToBST({values})")
    print(f"  Expected inorder: {expected}")
    print(f"  Got inorder:      {inorder_values(result)}")
    print()


print("=== GFG: Binary Tree to BST ===\n")
run_test([4, 2, 6, 1, 3], [1, 2, 3, 4, 6])
run_test([5, 3, 6, 2, 1, 4], [1, 2, 3, 4, 5, 6])
