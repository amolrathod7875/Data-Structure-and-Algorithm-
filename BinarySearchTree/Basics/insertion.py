from collections import deque

class Node :
    def __init__(self, val):
        self.data = val 
        self.left = None 
        self.right = None 

def insert(root, key):
    temp = Node(key)

    if root is None:
        return temp

    curr = root

    while curr is not None :
        if curr.data == key :
            return root
        elif curr.data > key and curr.left is not None :
            curr = curr.left
        elif curr.data < key and curr.right is not None :
            curr = curr.right 
        else:
            break

    if curr.data > key :
        curr.left = temp
    else:
        curr.right = temp 

    return root


if __name__ == "__main__":
    root = Node(2)
    root.left = Node(1)
    root.right = Node(3)
    root.right.right = Node(6)

    key = 8

    root = insert(root, key)

    q = deque([root])

    res = []
    first = True 

    while q :
        curr = q.popleft()

        if not first :
            res.append(", ")
        first = False

        if curr is not None:
            res.append(str(curr.data))
            q.append(curr.left)
            q.append(curr.right)
        else:
            res.append("N")
    print("["+"".join(res) + "]")