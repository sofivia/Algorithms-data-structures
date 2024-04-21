from bst import insert, search, delete


def create_tree():
    root = None
    root = insert(root, 50)
    root = insert(root, 30)
    root = insert(root, 20)
    root = insert(root, 40)
    root = insert(root, 70)
    root = insert(root, 60)
    #         50
    #       /    \
    #      30      70
    #     /  \   /
    #    20  40 60
    return root


def test_insert():
    root = insert(None, 0)
    assert root.key == 0


def test_search():
    root = create_tree()
    assert search(root, 30).key == 30
    assert search(root, 0) is None


def test_delete():
    root = create_tree()
    root = delete(root, 30)
    assert search(root, 30) is None
    assert search(root, 40).key == 40


def test_insert_same():
    root = insert(None, 20)
    root = insert(root, 20)
    assert root.key == 20
    assert root.left.key == 20
    assert root.right is None


def test_delete_node():
    root = create_tree()
    root = delete(root, 20)
    assert search(root, 20) is None
    assert search(root, 30).left is None


def test_delete_node_with_one_child():
    root = create_tree()
    root = delete(root, 30)
    assert search(root, 30) is None
    assert search(root, 40).key == 40


def test_delete_root_node():
    root = None
    root = insert(root, 50)
    root = delete(root, 50)
    assert root is None


def test_delete_nonexistent():
    tree = create_tree()
    root = delete(tree, 100)
    assert root is tree


def test_check_elements_positions():
    root = create_tree()
    assert root.key == 50
    assert root.left.key == 30
    assert root.left.left.key == 20
    assert root.left.right.key == 40
    assert root.right.key == 70
    assert root.right.left.key == 60


def test_delete_all_keys_with_check_positions():
    root = create_tree()
    root = delete(root, 50)
    #         60
    #       /    \
    #      30     70
    #     /  \
    #    20  40
    assert root.key == 60
    assert root.left.key == 30
    assert root.left.left.key == 20
    assert root.left.right.key == 40
    assert root.right.key == 70
    root = delete(root, 60)
    #         70
    #       /
    #      30
    #     /  \
    #    20  40
    assert root.key == 70
    assert root.left.key == 30
    assert root.left.left.key == 20
    assert root.left.right.key == 40
    root = delete(root, 70)
    #         30
    #       /    \
    #      20     40
    assert root.key == 30
    assert root.left.key == 20
    assert root.right.key == 40
    root = delete(root, 30)
    #         40
    #       /
    #      20
    assert root.key == 40
    assert root.left.key == 20
    root = delete(root, 40)
    #         20
    assert root.key == 20
    root = delete(root, 20)
    assert root is None
