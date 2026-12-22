from BinarySearchTree.LC_109.code import ListNode, Solution


def build_list(values):
    dummy = ListNode(0)
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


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


def run_test(values, expected):
    head = build_list(values)
    sol = Solution()
    root = sol.sortedListToBST(head)

    status = "PASS" if inorder_values(root) == expected else "FAIL"
    print(f"{status}: sortedListToBST({values})")
    print(f"  Expected inorder: {expected}")
    print(f"  Got inorder:      {inorder_values(root)}")
    print()


print("=== LC 109: Sorted List to BST ===\n")
run_test([3, 5, 7, 9, 11], [3, 5, 7, 9, 11])
run_test([1], [1])
run_test([], [])
