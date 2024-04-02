import time
import gc
from heap import Heap


def time_create_heap_two_nodes(array):
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    Heap(array, 2)
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start


def time_create_heap_five_nodes(array):
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    Heap(array, 5)
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start


def time_create_heap_seven_nodes(array):
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    Heap(array, 7)
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start


def time_rm_peak_heap_two_nodes(array, number):
    heap = Heap(array, 2)
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    for _ in range(number):
        heap.peak_remove()
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start


def time_rm_peak_heap_five_nodes(array, number):
    heap = Heap(array, 5)
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    for _ in range(number):
        heap.peak_remove()
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start


def time_rm_peak_heap_seven_nodes(array, number):
    heap = Heap(array, 7)
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    for _ in range(number):
        heap.peak_remove()
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start
