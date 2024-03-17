import time
import gc
from bubble_sort import bubble_sort
from insertion_sort import insertion_sort
from quick_sort import quick_sort
from selection_sort import selection_sort


def time_bubble_sort(array):
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    bubble_sort(array)
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start


def time_insertion_sort(array):
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    insertion_sort(array)
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start


def time_quick_sort(array):
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    quick_sort(array)
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start


def time_selection_sort(array):
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    selection_sort(array)
    stop = time.process_time()

    if gc_old:
        gc.enable()

    return stop - start
