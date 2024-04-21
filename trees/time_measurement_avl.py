import time
import gc
from avl import search, insert


def time_create_tree_avl(array):
    root = None
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()

    for i in range(len(array)):
        root = insert(root, array[i])

    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start


def time_search_elements_avl(array):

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
