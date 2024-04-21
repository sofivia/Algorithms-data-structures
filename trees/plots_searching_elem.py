from matplotlib import pyplot as plt
from time_measurement_avl import time_search_elements_avl
from time_measurement_bst import time_search_elements_bst


def create_axes_search_elem(random_list):
    numbers = [1000, 2000, 3000, 4000,
               5000, 6000, 7000, 8000, 9000, 10000]
    time_search_avl_tree = []
    time_search_bst_tree = []

    for elem in numbers:
        new_list = random_list[:elem+1]
        taken_time_avl = time_search_elements_avl(new_list)
        time_search_avl_tree.append(taken_time_avl)

        taken_time_bst = time_search_elements_bst(new_list)
        time_search_bst_tree.append(taken_time_bst)
    return numbers, time_search_avl_tree, time_search_bst_tree


def plot_searching_elem(random_list):

    x, y_avl, y_bst = create_axes_search_elem(random_list)
    plt.plot(x, y_avl, label='AVL-Tree', marker='o')

    plt.plot(x, y_bst, label='BST-Tree', marker='o')

    plt.xlabel('Number of numbers in list')
    plt.ylabel('Time, seconds')

    plt.title('Searching elements')

    plt.legend()

    plt.savefig("searching_elem.png")
