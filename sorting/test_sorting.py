
from bubble_sort import bubble_sort
from insertion_sort import insertion_sort
from selection_sort import selection_sort
from quick_sort import quick_sort



def test_bubble_in_random_order():
    some_list = [23, 0, -9, 34, 1, 54, -100]
    new_list = bubble_sort(some_list)
    assert new_list == [-100, -9, 0, 1, 23, 34, 54]


def test_bubble_in_correct_order():
    some_list = [-100, -9, 0, 1, 23, 34, 54]
    new_list = bubble_sort(some_list)
    assert new_list == [-100, -9, 0, 1, 23, 34, 54]


def test_bubble_in_reverse_order():
    some_list = [54, 34, 23, 1, 0, -9, -100]
    new_list = bubble_sort(some_list)
    assert new_list == [-100, -9, 0, 1, 23, 34, 54]


def test_insertion_in_random_order():
    some_list = [23, 0, -9, 34, 1, 54, -100]
    new_list = insertion_sort(some_list)
    assert new_list == [-100, -9, 0, 1, 23, 34, 54]


def test_insertion_in_correct_order():
    some_list = [-100, -9, 0, 1, 23, 34, 54]
    new_list = insertion_sort(some_list)
    assert new_list == [-100, -9, 0, 1, 23, 34, 54]


def test_insertion_in_reverse_order():
    some_list = [54, 34, 23, 1, 0, -9, -100]
    new_list = insertion_sort(some_list)
    assert new_list == [-100, -9, 0, 1, 23, 34, 54]


def test_selection_in_random_order():
    some_list = [23, 0, -9, 34, 1, 54, -100]
    new_list = selection_sort(some_list)
    assert new_list == [-100, -9, 0, 1, 23, 34, 54]


def test_selection_in_correct_order():
    some_list = [-100, -9, 0, 1, 23, 34, 54]
    new_list = selection_sort(some_list)
    assert new_list == [-100, -9, 0, 1, 23, 34, 54]


def test_selection_in_reverse_order():
    some_list = [54, 34, 23, 1, 0, -9, -100]
    new_list = selection_sort(some_list)
    assert new_list == [-100, -9, 0, 1, 23, 34, 54]


def test_quicksort_in_random_order():
    some_list = [23, 0, -9, 34, 1, 54, -100]
    new_list = quick_sort(some_list)
    assert new_list == [-100, -9, 0, 1, 23, 34, 54]


def test_quicksort_in_correct_order():
    some_list = [-100, -9, 0, 1, 23, 34, 54]
    new_list = quick_sort(some_list)
    assert new_list == [-100, -9, 0, 1, 23, 34, 54]


def test_quicksort_in_reverse_order():
    some_list = [54, 34, 23, 1, 0, -9, -100]
    new_list = quick_sort(some_list)
    assert new_list == [-100, -9, 0, 1, 23, 34, 54]