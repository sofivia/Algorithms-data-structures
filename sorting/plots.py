from matplotlib import pyplot as plt
from time_of_sorts import (time_bubble_sort,
                           time_insertion_sort,
                           time_quick_sort, time_selection_sort)
from read_from_file import read_words_from_file


def create_axes(filename):
    words = [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000]
    timing_bubble = []
    for elem in words:
        new_list = read_words_from_file(filename, elem)
        taken_time = time_bubble_sort(new_list)
        timing_bubble.append(taken_time)
    timing_insert = []
    for elem in words:
        new_list = read_words_from_file(filename, elem)
        taken_time = time_insertion_sort(new_list)
        timing_insert.append(taken_time)
    timing_select = []
    for elem in words:
        new_list = read_words_from_file(filename, elem)
        taken_time = time_selection_sort(new_list)
        timing_select.append(taken_time)
    timing_quick = []
    for elem in words:
        new_list = read_words_from_file(filename, elem)
        taken_time = time_quick_sort(new_list)
        timing_quick.append(taken_time)

    return words, timing_bubble, timing_insert, timing_select, timing_quick


def plots_sorts(filename):

    x, y_bubble, y_insert, y_select, y_quick = create_axes(filename)
    plt.plot(x, y_bubble, label='Bubble Sort', marker='o')

    plt.plot(x, y_insert, label='Insertion Sort', marker='o')

    plt.plot(x, y_select, label='Selection Sort', marker='o')

    plt.plot(x, y_quick, label='Quick Sort', marker='o')
    plt.xlabel('Number of words in list')
    plt.ylabel('Time, seconds')

    plt.legend()

    plt.show()


def plots_of_each_sort(filename):
    x, y_bubble, y_insert, y_select, y_quick = create_axes(filename)
    fig, axs = plt.subplots(nrows=2, ncols=2)

    fig. suptitle('Plots of sorts')

    axs[0, 0].plot(x, y_bubble, marker='o')
    axs[0, 0].set_title('Bubble sort')
    axs[0, 0].set_xlabel('Number of words')
    axs[0, 0].set_ylabel('Time, seconds')

    axs[0, 1].plot(x, y_insert, marker='o', color='orange')
    axs[0, 1].set_title('Insertion sort')
    axs[0, 1].set_xlabel('Number of words')
    axs[0, 1].set_ylabel('Time, seconds')

    axs[1, 0].plot(x, y_select, marker='o', color='red')
    axs[1, 0].set_title('Selection sort')
    axs[1, 0].set_xlabel('Number of words')
    axs[1, 0].set_ylabel('Time, seconds')

    axs[1, 1].plot(x, y_quick, marker='o', color='green')
    axs[1, 1].set_title('Quick sort')
    axs[1, 1].set_xlabel('Number of words')
    axs[1, 1].set_ylabel('Time, seconds')

    plt.tight_layout()

    plt.show()
