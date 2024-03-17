def selection_sort(my_array):
    res_array = my_array.copy()
    array_length = len(res_array)
    for i in range(array_length):
        current_index = i
        for j in range(i+1, array_length):
            if res_array[current_index] > res_array[j]:
                current_index = j
        res_array[i], res_array[current_index] = res_array[current_index], res_array[i]

    return res_array


