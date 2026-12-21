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


def run_test(values, k, expected):
    root = build_tree(values)
    sol = Solution()
    r = sol.sum(root, k)

    status = "PASS" if r == expected else "FAIL"
    print(f"{status}: sum({values}, {k}) -> {r} (expected {expected})")
    print()


print("=== GFG: Sum of k Smallest in BST ===\n")
run_test([50, 30, 70, 20, 40, 60, 80], 3, 90)
run_test([50, 30, 70, 20, 40, 60, 80], 2, 50)
run_test([50, 30, 70, 20, 40, 60, 80], 7, 350)
