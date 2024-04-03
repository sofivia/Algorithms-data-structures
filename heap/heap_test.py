import pytest
from heap import Heap

def test_init_empty():
    my_heap = Heap()
    assert my_heap.heap == []
    assert my_heap.nodes == 2

def test_init_no_nodes():
    my_heap = Heap([3, 2, 1])
    assert my_heap.heap == [3, 2, 1]
    assert my_heap.nodes == 2

def test_init():
    my_heap = Heap([3, 2, 1], 3)
    assert my_heap.heap == [3, 2, 1]
    assert my_heap.nodes == 3

def test_init_random_order_two():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2])
    assert my_heap.heap == [8, 3, 7, 1, 0, 6, 2]
    assert my_heap.nodes == 2

def test_add_element_smallest_two():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2])
    my_heap.add_element(-2)
    assert my_heap.heap == [8, 3, 7, 1, 0, 6, 2, -2]

def test_add_element_random_two():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2])
    my_heap.add_element(4)
    assert my_heap.heap == [8, 4, 7, 3, 0, 6, 2, 1]

def test_add_element_largest_two():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2])
    my_heap.add_element(10)
    assert my_heap.heap == [10, 8, 7, 3, 0, 6, 2, 1]

def test_peak_remove_two():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2])
    my_heap.peak_remove()
    assert my_heap.heap == [7, 3, 6, 1, 0, 2]

def test_peak_remove_empty():
    my_heap = Heap()
    assert my_heap.peak_remove() == None

def test_print_heap_empty(capsys):
    my_heap = Heap()
    my_heap.print_heap()
    captured = capsys.readouterr()
    assert captured.out == "Heap is empty.\n"

def test_print_heap_two(capsys):
    my_heap = Heap([10, 8, 6, 3, 7, 5, 2])
    my_heap.print_heap()
    captured = capsys.readouterr()
    assert captured.out == """Level 0 : 10 
Level 1 : 8 6 
Level 2 : 3 7 5 2 
"""

def test_init_random_order_five():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2], 5)
    assert my_heap.heap == [8, 2, 7, 3, 0, 6, 1]
    assert my_heap.nodes == 5

def test_add_element_smallest_five():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2], 5)
    my_heap.add_element(-2)
    assert my_heap.heap == [8, 2, 7, 3, 0, 6, 1, -2]

def test_add_element_random_five():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2], 5)
    my_heap.add_element(4)
    assert my_heap.heap == [8, 4, 7, 3, 0, 6, 1, 2]

def test_add_element_largest_five():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2], 5)
    my_heap.add_element(10)
    assert my_heap.heap == [10, 8, 7, 3, 0, 6, 1, 2]

def test_peak_remove_five():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2],5)
    my_heap.peak_remove()
    assert my_heap.heap == [7, 2, 1, 3, 0, 6]

def test_print_heap_five(capsys):
    my_heap = Heap([10, 8, 6, 3, 7, 5, 2], 5)
    my_heap.print_heap()
    captured = capsys.readouterr()
    assert captured.out == """Level 0 : 10 
Level 1 : 8 6 3 7 5 
Level 2 : 2 
"""

def test_init_random_order_seven():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2], 7)
    assert my_heap.heap == [8, 1, 7, 3, 0, 6, 2]
    assert my_heap.nodes == 7

def test_add_element_smallest_seven():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2], 7)
    my_heap.add_element(-2)
    assert my_heap.heap == [8, 1, 7, 3, 0, 6, 2, -2]

def test_add_element_random_seven():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2, 1, 3, 6], 7)
    my_heap.add_element(7)
    assert my_heap.heap == [8, 7, 7, 3, 0, 6, 2, 1, 3, 1, 6]

def test_add_element_largest_seven():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2], 7)
    my_heap.add_element(10)
    assert my_heap.heap == [10, 1, 7, 3, 0, 6, 2, 8]

def test_peak_remove_seven():
    my_heap = Heap([6, 1, 7, 3, 0, 8, 2], 7)
    my_heap.peak_remove()
    assert my_heap.heap == [7, 1, 2, 3, 0, 6]

def test_print_heap_seven(capsys):
    my_heap = Heap([10, 8, 6, 3, 7, 5, 2], 7)
    my_heap.print_heap()
    captured = capsys.readouterr()
    assert captured.out == """Level 0 : 10 
Level 1 : 8 6 3 7 5 2 
"""