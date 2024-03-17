def partition(my_array, begin, end):
    pivot = my_array[end]
    i = begin-1
    for j in range(begin, end):
        if my_array[j] <= pivot:
            i += 1
            my_array[i], my_array[j] = my_array[j], my_array[i]
    my_array[i+1], my_array[end] = my_array[end], my_array[i+1]
    i += 1
    return i


def quicksort(my_array, begin, end):
    if begin < end:
        part = partition(my_array, begin, end)
        quicksort(my_array, begin, part-1)
        quicksort(my_array, part+1, end)


def quick_sort(my_array):
    res_array = my_array.copy()
    array_length = len(res_array)
    quicksort(res_array, 0, array_length-1)
    return res_array

