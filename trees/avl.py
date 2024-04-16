class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 0

def search(root, key):
    if root is None or root.key == key:
        return root
 
    if root.key < key:
        return search(root.right, key)
 
    return search(root.left, key)

def get_height(root): 
    if not root: 
        return 0
  
    return root.height

def get_balance(root): 
    if not root: 
        return 0
  
    return get_height(root.left) - get_height(root.right)

def left_rotate(root): 
  
    left_node = root.right 
    left_left_node = left_node.left 

    left_node.left = root
    root.right = left_left_node

    root.height = max(get_height(root.left), get_height(root.right)) + 1
    left_node.height = max(get_height(left_node.left), get_height(left_node.right)) + 1
 
    return left_node
  
def right_rotate(root): 
    left_node = root.left 
    right_left_node = left_node.right 
  
    left_node.right = root
    root.left = right_left_node
 
    root.height = max(get_height(root.left), get_height(root.right)) + 1
    left_node.height = max(get_height(left_node.left), get_height(left_node.right)) + 1

    return left_node 
  

def insert(root, key): 
      
    if root is None: 
        return root 
    elif key < root.val: 
        root.left = insert(root.left, key) 
    else: 
        root.right = insert(root.right, key) 

    root.height = max(get_height(root.left), get_height(root.right)) + 1
    balance = get_balance(root) 
 
    if balance > 1 and key < root.left.key: 
        return right_rotate(root) 
  
    if balance < -1 and key > root.right.key: 
        return left_rotate(root) 
  
    if balance > 1 and key > root.left.key: 
        root.left = left_rotate(root.left) 
        return right_rotate(root) 

    if balance < -1 and key < root.right.key: 
        root.right = right_rotate(root.right) 
        return left_rotate(root) 
  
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