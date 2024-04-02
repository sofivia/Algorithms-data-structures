class Heap:
    def __init__(self, nodes_list=None, num_nodes=2):
        if not nodes_list:
            self.heap = []
        else:
            self.heap = nodes_list

        self.nodes = num_nodes
        self.build_heap()

    def build_heap(self):
        length = len(self.heap)
        for i in range((length-1)//self.nodes, -1, -1):
            self.heap_to_down(i)

    def add_element(self, element):
        self.heap.append(element)
        self.heap_to_up(len(self.heap) - 1)

    def peak_remove(self):
        if len(self.heap) == 0:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        max_el = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.heap_to_down(0)
        return max_el

    def heap_to_up(self, ind):
        parent_ind = (ind - 1) // self.nodes
        while ind > 0 and self.heap[ind] > self.heap[parent_ind]:
            self.heap[ind], self.heap[parent_ind] = self.heap[parent_ind], self.heap[ind]
            ind = parent_ind
            parent_ind = (ind - 1) // self.nodes

    def heap_to_down(self, ind):
        while True:
            max = ind
            for i in range(1, self.nodes + 1):
                child_ind = self.nodes * ind + i
                if child_ind < len(self.heap) and self.heap[child_ind] > self.heap[max]:
                    max = child_ind

            if max != ind:
                self.heap[ind], self.heap[max] = self.heap[max], self.heap[ind]
                ind = max
            else:
                break


    def print_heap(self):
        if len(self.heap) == 0:
            print("Heap is empty.")
            return
        
        ind = 0
        current_index = 0
        
        while len(self.heap) - current_index > 0:
            level_num = self.nodes ** ind
            level_elements = [self.heap[i] for i in range(current_index, min(current_index + level_num, len(self.heap)-1))]
            print("Level", ind, ": ", end="")
            for elem in level_elements:
                print(elem, end=" ")
            print()
            ind += 1
            current_index += level_num



max_heap = Heap([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5)
max_heap.print_heap()


max_heap.add_element(1)
max_heap.add_element(2)
max_heap.add_element(5)
max_heap.add_element(6)
max_heap.add_element(25)
max_heap.add_element(5)
max_heap.add_element(10)
max_heap.add_element(20)
max_heap.add_element(50)
max_heap.add_element(3)
max_heap.add_element(30)
max_heap.add_element(0)
max_heap.add_element(1)
max_heap.add_element(2)
max_heap.add_element(5)
max_heap.add_element(6)
max_heap.add_element(25)
max_heap.add_element(5)
max_heap.add_element(10)
max_heap.add_element(20)
max_heap.add_element(50)
max_heap.add_element(3)
max_heap.add_element(30)
max_heap.add_element(0)
max_heap.add_element(1)
max_heap.add_element(2)
max_heap.add_element(5)
max_heap.add_element(6)
max_heap.add_element(25)
max_heap.add_element(5)
max_heap.add_element(10)
max_heap.add_element(20)
max_heap.add_element(50)
max_heap.add_element(3)
max_heap.add_element(30)
max_heap.add_element(0)
max_heap.add_element(0)
max_heap.add_element(25)




max_heap.print_heap()
