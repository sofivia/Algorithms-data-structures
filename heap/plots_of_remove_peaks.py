from matplotlib import pyplot as plt
from heap_time import (time_rm_peak_heap_two_nodes,
                       time_rm_peak_heap_five_nodes,
                       time_rm_peak_heap_seven_nodes)


def create_axes_rm_peak_heap(random_list):
    numbers = [10000, 20000, 30000, 40000, 50000,
               60000, 70000, 80000, 90000, 100000]
    timing_rm_peak_heap_two_nodes = []
    timing_rm_peak_heap_five_nodes = []
    timing_rm_peak_heap_seven_nodes = []
    for elem in numbers:
        new_list = random_list[:elem+1]
        taken_time_two_rm = time_rm_peak_heap_two_nodes(new_list, elem)
        timing_rm_peak_heap_two_nodes.append(taken_time_two_rm)

        taken_time_five_rm = time_rm_peak_heap_five_nodes(new_list, elem)
        timing_rm_peak_heap_five_nodes.append(taken_time_five_rm)

        taken_time_seven_rm = time_rm_peak_heap_seven_nodes(new_list, elem)
        timing_rm_peak_heap_seven_nodes.append(taken_time_seven_rm)
    return (numbers, timing_rm_peak_heap_two_nodes,
            timing_rm_peak_heap_five_nodes, timing_rm_peak_heap_seven_nodes)


def plots_rm_peak_heap(random_list):

    x, y_two, y_five, y_seven = create_axes_rm_peak_heap(random_list)
    plt.plot(x, y_two, label='Two-nodes heap', marker='o')

    plt.plot(x, y_five, label='Five-nodes heap', marker='o')

    plt.plot(x, y_seven, label='Seven-nodes heap', marker='o')

    plt.xlabel('Number of numbers in list')
    plt.ylabel('Time, seconds')

    plt.title('Removing peaks in heap')

    plt.legend()

    plt.show()
