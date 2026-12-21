from code import Node, findPreSuc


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


def run_test(values, key, expected):
    root = build_tree(values)
    pre, suc = findPreSuc(root, key)

    pre_val = pre.data if pre else None
    suc_val = suc.data if suc else None

    status = "PASS" if (pre_val, suc_val) == expected else "FAIL"
    print(f"{status}: findPreSuc({values}, {key}) -> ({pre_val}, {suc_val})")
    print(f"  Expected: {expected}")
    print()


print("=== GFG: Predecessor and Successor in BST ===\n")
run_test([50, 30, 70, 20, 40, 60, 80], 65, (60, 70))
run_test([50, 30, 70, 20, 40, 60, 80], 35, (30, 40))
run_test([50, 30, 70, 20, 40, 60, 80], 15, (None, 20))
run_test([50, 30, 70, 20, 40, 60, 80], 85, (80, None))
run_test([50, 30, 70, 20, 40, 60, 80], 50, (40, 60))
