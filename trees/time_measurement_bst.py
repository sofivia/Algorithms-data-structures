import time
import gc
from bst import search, delete, insert


def time_create_tree_bst(array):
    node = None
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    for i in range(len(array)):
        node = insert(node, array[i])
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start


def time_search_elements_bst(array):
    root = None
    for i in range(len(array)):
        root = insert(root, array[i])

    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    for i in range(len(array)):
        search(root, array[i])
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start


def time_rem_elements_bst(array, number):
    root = None
    for i in range(len(array)):
        root = insert(root, array[i])

    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()

    for i in range(number):
        root = delete(root, array[i])
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start
