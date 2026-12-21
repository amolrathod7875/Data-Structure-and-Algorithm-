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


def run_test(values, low, high, expected):
    root = build_tree(values)
    sol = Solution()
    r = sol.nodesInRange(root, low, high)

    status = "PASS" if r == expected else "FAIL"
    print(f"{status}: nodesInRange({values}, {low}, {high}) -> {r}")
    print(f"  Expected: {expected}")
    print()


print("=== GFG: BST Keys in Range ===\n")
run_test([50, 30, 70, 20, 40, 60, 80], 35, 65, [40, 50, 60])
run_test([50, 30, 70, 20, 40, 60, 80], 0, 100, [20, 30, 40, 50, 60, 70, 80])
run_test([50, 30, 70, 20, 40, 60, 80], 45, 55, [50])
