def bubble_sort(my_array):
    res_array = my_array.copy()
    array_length = len(res_array)
    for i in range (array_length):
        swap = False
        for j in range(array_length - i - 1):
            if res_array[j] > res_array[j+1]:
                res_array[j], res_array[j+1] = res_array[j+1], res_array[j]
                swap = True
        if swap == False:
            break 

    return res_array

