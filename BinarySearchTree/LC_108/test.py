from BinarySearchTree.LC_108.code import Solution, TreeNode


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


def run_test(nums, expected):
    sol = Solution()
    root = sol.sortedArrayToBST(nums)

    status = "PASS" if inorder_values(root) == expected else "FAIL"
    print(f"{status}: sortedArrayToBST({nums})")
    print(f"  Expected inorder: {expected}")
    print(f"  Got inorder:      {inorder_values(root)}")
    print()


print("=== LC 108: Sorted Array to BST ===\n")
run_test([3, 5, 7, 9, 11], [3, 5, 7, 9, 11])
run_test([1], [1])
run_test([], [])
