from plots_of_creating_heap import plots_creating_heap
from plots_of_remove_peaks import plots_rm_peak_heap
import random


if __name__ == "__main__":
    print("To represent plot of heap creation enter: c, of deleting peak: r")
    enter = input()
    random_list = [random.randint(1, 300000) for _ in range(100000)]
    if enter == 'c':
        plots_creating_heap(random_list)
    elif enter == 'r':
        plots_rm_peak_heap(random_list)
