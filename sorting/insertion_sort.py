def insertion_sort(my_array):
    res_array = my_array.copy()
    array_length = len(res_array)
    for i in range(1, array_length):
        j = i
        while j > 0 and res_array[j-1] > res_array[j]:
            res_array[j], res_array[j-1] = res_array[j-1], res_array[j]
            j -= 1

    return res_array


    