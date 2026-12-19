from collections import deque

class Node :
    def __init__(self, item):
        self.data = item 
        self.left = None
        self.right = None 
def search(root, key):
    present = False
    while root is not None :
        if root.data == key:
            present = True
            break
        elif root.data > key :
            root = root.left
        else:
            root = root.right 
    return present

if __name__ == "__main__":
    root = Node(6)
    root.left = Node(2)
    root.right = Node(8)
    root.right.left = Node(7)
    root.right.right = Node(9)

    key = 10

    print(search(root, key))