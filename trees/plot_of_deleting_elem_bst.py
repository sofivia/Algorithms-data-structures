from matplotlib import pyplot as plt
from time_measurement_bst import time_rem_elements_bst


def create_axes_delete_elem(random_list):
    numbers = [1000, 2000, 3000, 4000,
               5000, 6000, 7000, 8000, 9000, 10000]
    time_delete_elem_bst = []

    for elem in numbers:
        new_list = random_list[:elem+1]
        taken_time_bst = time_rem_elements_bst(new_list, elem)
        time_delete_elem_bst.append(taken_time_bst)

    return numbers, time_delete_elem_bst


def plots_deleting_elem(random_list):

    x, y_bst = create_axes_delete_elem(random_list)

    plt.plot(x, y_bst, label='BST-Tree', marker='o')

    plt.xlabel('Number of numbers in list')
    plt.ylabel('Time, seconds')

    plt.title('Deleting elements')

    plt.legend()

    plt.savefig("delete_elem_bst.png")
