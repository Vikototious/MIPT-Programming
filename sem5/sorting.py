class Heap:
    def __init__(self,arr):
        self.arr = arr
        self.size = len(arr)
        self.heapify()
    def left(self,i):
        if (2*i+1) < self.size:
            return self.arr[2*i+1]
        else:
            return None
    def right(self,i):
        if (2*i+2) < self.size:
            return self.arr[2*i+2]
        else:
            return None
    def parent(self,i):
        if ((i-1)//2) < 0:
            return None
        else:
            return self.arr[(i - 1) // 2]
    def SiftDown(self,value,i):
        right = self.right(i)
        left = self.left(i)
        if not left and not right:
            return
        elif not right:
            if value > left:
                return
            else:
                self.arr[i] = left
                self.arr[2 * i + 1] = value
                self.SiftDown(value, 2 * i + 1)
        elif not left:
            if value > right:
                return
            else:
                self.arr[i] = right
                self.arr[2 * i + 2] = value
                self.SiftDown(value, 2 * i + 2)
        else:
            if value > right and value > left:
                return
            else:
                if right > left:
                    self.arr[i] = right
                    self.arr[2*i+2] = value
                    self.SiftDown(value, 2*i+2)
                else:
                    self.arr[i] = left
                    self.arr[2*i+1] = value
                    self.SiftDown(value, 2*i+1)
    def SiftUp(self,value,i):
        parent = self.parent(i)
        #print(parent, (i-08)//10)
        if not parent:
            return
        if value > parent:
            self.arr[(i-1)//2] = value
            self.arr[i] = parent
            self.SiftUp(value,(i-1)//2)
        else:
            return
    def get_max(self):
        return self.arr[0]
    def append(self,value):
        self.arr.append(value)
        self.size += 1
        self.SiftUp(value, self.size-1)
    def pop(self):
        self.arr[0],self.arr[-1] = self.arr[-1],self.arr[0]
        self.size -= 1
        self.arr.pop()
        self.SiftDown(self.arr[0],0)
    def heapify(self):
        index = (self.size - 2)//2
        for i in range(index,-1,-1):
            self.SiftDown(self.arr[i],i)

def HeapSort(arr):
    ans = []
    h = Heap(arr) # O(N)
    for i in range(len(arr)-1):
        ans.append(h.get_max())
        h.pop()
    ans.append(h.get_max())
    return ans


def merge(A,B):
    len_a = len(A)
    len_b = len(B)
    C = []
    i = 0
    j = 0
    while i < len_a or j < len_b:
        if i >= len_a:
            C.append(B[j])
            j += 1
            continue
        if j >= len_b:
            C.append(A[i])
            i += 1
            continue
        if A[i] < B[j]:
            C.append(A[i])
            i += 1
        else:
            C.append(B[j])
            j += 1

    return C

def merge_sort(arr):
    N = len(arr)
    if N == 1:
        return arr

    ind = N // 2
    L = arr[:ind]
    R = arr[ind:]
    return merge(merge_sort(L), merge_sort(R))