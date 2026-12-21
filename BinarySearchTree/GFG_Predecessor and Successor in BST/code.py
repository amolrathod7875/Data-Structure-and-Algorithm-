class Node :
    def __init__(self, data):
        self.data = data 
        self.left = None 
        self.right = None 

def findPredecessor(root, key):
    predecessor = None 
    while root is not None:
        if key > root.data :
            predecessor = root
            root = root.right 
        else:
            root = root.left 
    return predecessor 

def findSuccessor(root, key):
    successor = None
    while root is not None:
        if key < root.data :
            successor = root
            root = root.left 
        else:
            root = root.right 
    return successor 

def findPreSuc(root, key):
    return [findPredecessor(root, key), findSuccessor(root, key)]


if __name__ == "__main__":
    root = Node(50)
    root.left = Node(30)
    root.right = Node(70)
    root.left.left = Node(20)
    root.left.right = Node(40)
    root.right.left = Node(60)
    root.right.right = Node(80)

    key = 65 
    pre, suc = findPreSuc(root, key)
    print((pre.data if pre else "NULL"), 
          (suc.data if suc else "NULL"))
