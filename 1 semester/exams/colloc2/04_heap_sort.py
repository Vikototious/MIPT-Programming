import math

'''
мы строим max-heap, т.е. корень больше своих потомков
[9, 7, 5, 2, 4, 1, 3]

внутренние операции с кучей
1) просевание вверх
2) просеивание вниз

операции с кучей:
1) вставка элемента в конец кучи
2) сортировка произвольного массива кучей

'''



class Heap:    
    def __str__(self):
        if not self.heap:
            return "Куча пуста"

        height = math.floor(math.log2(len(self.heap))) + 1
        index = 0
        lines = []

        for level in range(height):
            level_items = self.heap[index : index + 2**level]
            index += 2**level

            leading_spaces = " " * (2 ** (height - level) - 1)
            between_spaces = " " * (2 ** (height - level + 1) - 1)

            lines.append(
                leading_spaces
                + between_spaces.join(f"{val:2}" for val in level_items)
            )

        return "\n".join(lines)
    
    
    def __init__(self, arr = list()):
        self.heap = list(arr)
        self.heap_size = len(arr)
        self._build_heap()
    
    
    def _sift_up(self, index):
        while index > 0 and self.heap[index] > self.heap[(index - 1) // 2]:
            self.heap[index], self.heap[(index - 1) // 2] = self.heap[(index - 1) // 2], self.heap[index]
            index = (index - 1) // 2
            
            
    def _sift_down(self, index):
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index
            
            if left < self.heap_size and self.heap[largest] < self.heap[left]:
                largest = left
                
            if right < self.heap_size and self.heap[largest] < self.heap[right]:
                largest = right
            
            if largest != index:
                self.heap[largest], self.heap[index] = self.heap[index], self.heap[largest]
                index = largest
            else:
                break
            
    
    def push(self, element):
        self.heap_size += 1
        self.heap.append(element)
        self._sift_up(self.heap_size - 1)
        
    
    def extract_max(self):
        mx = self.heap[0]
        self.heap_size -= 1
        
        if self.heap_size > 0:
            self.heap[0] = self.heap.pop()
            self._sift_down(0)
        else:
            self.heap.pop()
            
        return mx
    
    def __len__(self):
        return self.heap_size
    
    def build_heap(self):
        for end in range(len(self.heap) // 2 - 1, -1, -1):
            self._sift_down(end)
    
    def heap_sort(self):
        tmp = Heap(self.heap)
        res = [None] * len(self.heap)
        
        for i in range(len(self.heap)):
            res[i] = tmp.extract_max()
            
        return res
        

heap1 = Heap([9, 7, 5, 2, 4, 1, 3])
print(heap1)

heap2 = Heap([9, 7, 5, 2, 4, 1, 3])
print(heap2)
print(heap2.heap_sort())
print(heap2)

#heap1.push(8)
#print(heap1)
#print(heap1.extract_max())  
#print(heap1)