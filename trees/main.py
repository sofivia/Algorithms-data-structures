from plots_of_creating_trees import plots_creating_trees
from plots_searching_elem import plot_searching_elem
from plot_of_deleting_elem_bst import plots_deleting_elem
import random


if __name__ == "__main__":
    print("To represent plot of trees creation enter: c")
    print("To represent plot of searching elements: s")
    print("To represent plot of deleting elements(BST): d")
    enter = input()
    random_list = [random.randint(1, 30000) for _ in range(10000)]
    if enter == 'c':
        plots_creating_trees(random_list)
    elif enter == 's':
        plot_searching_elem(random_list)
    elif enter == 'd':
        plots_deleting_elem(random_list)
