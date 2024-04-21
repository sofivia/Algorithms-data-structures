from avl import (insert, search, get_height, get_balance,
                 left_rotate, right_rotate)


def create_tree():
    root = None
    root = insert(root, 20)
    root = insert(root, 37)
    root = insert(root, 38)
    root = insert(root, 1)
    root = insert(root, 2)
    root = insert(root, 30)
    root = insert(root, 40)
    root = insert(root, 35)
    root = insert(root, 36)
    root = insert(root, 8)
    root = insert(root, 10)
    root = insert(root, 35)
    #         20
    #       /    \
    #      2      37
    #     / \    /   \
    #    1   8  35   38
    #          /  \     \
    #         30   36   40
    return root


def test_init_empty_by_first_elem():
    root = None
    root = insert(root, 20)
    assert root.key == 20
    assert root.left is None
    assert root.right is None
    assert root.height == 1


def test_init():
    root = None
    root = insert(root, 20)
    root = insert(root, 30)
    root = insert(root, 40)
    root = insert(root, 50)
    assert root.key == 30
    assert root.left.key == 20
    assert root.right.key == 40
    assert root.height == 3


def test_full_tree():
    root = create_tree()
    assert root.key == 20
    assert root.left.key == 2
    assert root.right.key == 37
    assert root.left.left.key == 1
    assert root.left.right.key == 8
    assert root.left.right.right.key == 10
    assert root.right.left.key == 35
    assert root.right.right.key == 38
    assert root.right.right.right.key == 40
    assert root.right.left.right.key == 36
    assert root.right.left.left.key == 30


def test_insert_duplicate_key():
    root = create_tree()
    root = insert(root, 10)
    assert root is root
    assert root.left.left.left.key == 1
    assert root.left.right.right.key == 10


def test_search_elements():
    root = create_tree()
    assert search(root, 10).key == 10
    assert search(root, 100) is None


def test_height():
    root = None
    root = insert(root, 10)
    assert get_height(root) == 1

    root = insert(root, 5)
    assert get_height(root) == 2

    root = insert(root, 15)
    assert get_height(root) == 2

    root = insert(root, 12)
    assert get_height(root) == 3


def test_balance():
    root = None
    assert get_balance(root) == 0

    root = insert(root, 10)
    assert get_balance(root) == 0

    root = insert(root, 5)
    assert get_balance(root) == 1

    root = insert(root, 15)
    assert get_balance(root) == 0

    root = insert(root, 12)
    assert get_balance(root) == -1


def test_left_rotate():
    root = None
    root = insert(root, 10)
    root = insert(root, 15)
    root = insert(root, 20)
    root = left_rotate(root)
    assert root.key == 20
    assert root.left.key == 15
    assert root.left.left.key == 10


def test_right_rotate():
    root = None
    root = insert(root, 10)
    root = insert(root, 15)
    root = insert(root, 20)
    root = right_rotate(root)
    assert root.key == 10
    assert root.right.key == 15
    assert root.right.right.key == 20
