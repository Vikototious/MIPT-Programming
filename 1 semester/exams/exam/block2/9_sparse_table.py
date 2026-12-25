import math

class SparseTable:
    def __init__(self, arr):
        n = len(arr)
        
        height = int(math.log2(n)) + 1
        
        self.st = [[float("INF") for _ in range(n)] for _ in range(height)]
        for i in range(len(arr)):
            self.st[0][i] = arr[i]
        
        for line in self.st:
            print(line)
        
        for k in range(1, height):
            half = 1 << (k - 1)
            full = 1 << k
            for i in range(n - full + 1):
                self.st[k][i] = min(
                    self.st[k - 1][i],
                    self.st[k - 1][i + half]
                )
                    
        for line in self.st:
            print(line)                
                    
    def query(self, l, r):
        k = int(math.log2(r - l))
        return min(self.st[k][l], self.st[k][r - 2 ** k])
        
A = SparseTable([5, 2, 7, 3, 6, 1, 4])

print(A.query(1, 4))