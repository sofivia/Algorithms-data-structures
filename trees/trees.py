class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(node, key):
    if node is None:
        return Node(key)
 
    if key <= node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
 
    return node

def search(root, key):
    if root is None or root.key == key:
        return root
 
    if root.key < key:
        return search(root.right, key)
 
    return search(root.left, key)

def delete(root, key):
    if root is None:
        return root
 
    if root.key > key:
        root.left = delete(root.left, key)
        return root
    
    elif root.key < key:
        root.right = delete(root.right, key)
        return root
 
    if root.left is None:
        temp = root.right
        del root
        return temp
    
    elif root.right is None:
        temp = root.left
        del root
        return temp
 
    else:
        succParent = root
 
        succ = root.right
        while succ.left is not None:
            succParent = succ
            succ = succ.left

        if succParent != root:
            succParent.left = succ.right
        else:
            succParent.right = succ.right
 
        root.key = succ.key
 
        del succ
        return root
    
spaces = [10]

def printing(root, pos):
    if (root == None):
        return

    pos += spaces[0]
 
    printing(root.right, pos)
 
    print()

    for i in range(spaces[0], pos):
        print(end=" ")

    print(root.key)

    printing(root.left, pos)
    
def print_tree(root):
    printing(root, 0)

root = None
root = insert(root, 50)
root = insert(root, 30)
root = insert(root, 20)
root = insert(root, 40)
root = insert(root, 70)
root = insert(root, 60)

print_tree(root)
 