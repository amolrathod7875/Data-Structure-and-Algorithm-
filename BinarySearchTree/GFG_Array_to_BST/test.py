from code import Node, Solution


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


def run_test(arr, expected):
    sol = Solution()
    root = sol.sortedArrayToBST(arr)

    status = "PASS" if inorder_values(root) == expected else "FAIL"
    print(f"{status}: sortedArrayToBST({arr})")
    print(f"  Expected inorder: {expected}")
    print(f"  Got inorder:      {inorder_values(root)}")
    print()


print("=== GFG: Array to BST ===\n")
run_test([3, 5, 7, 9, 11], [3, 5, 7, 9, 11])
run_test([1], [1])
run_test([], [])
