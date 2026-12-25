from fractions import * 
import copy

class Matrix:
    def __init__(self, matrix, height = None, width = None):
        if matrix == 0:
            self.matrix = [[0 for _ in range(width)] for _ in range(height)]
        elif matrix == 1:
            if width != None and height != width:
                raise ValueError('Identity matrix must be square in size. Call mathematicians for help')
            result = [[0 for _ in range(height)] for _ in range(height)]
            for i in range(height):
                result[i][i] = 1
            self.matrix = result
        else:
            self.matrix = [list(row) for row in matrix]
        self.height = len(self.matrix)
        self.width = len(self.matrix[0])
        
        max_len = 0
        for row in self.matrix:
            for number in row:
                max_len = max(max_len, len(str(number)))
        self.max_len = max_len
     
    
    def __add__(self, other):
        if self.width != other.width or self.height != other.height:
            raise ValueError('Matrices must be the same in size. Call mathematicians for help.')
        else:
            result = [[0] * self.width for j in range(self.height)]
            
            for i in range(self.height):
                for j in range(self.width):
                    result[i][j] = self.matrix[i][j] + other.matrix[i][j]

        return Matrix(result)


    def __sub__(self, other):
        if self.width != other.width or self.height != other.height:
            raise ValueError('Matrices must be the same in size. Call mathematicians for help.')
        else:
            other *= -1
            
            result = [[0] * self.width for j in range(self.height)]
        
            for i in range(self.height):
                for j in range(self.width):
                    result[i][j] = self.matrix[i][j] + other.matrix[i][j]

            return Matrix(result)
    
    
    def __mul__(self, other):
        if isinstance(self, Matrix) and isinstance(other, Matrix):
            if self.width != other.height:
                raise ValueError('Height of the first matrix must be the same as of the second. Call mathematicians for help.')
            result = [[0] * other.width for j in range(self.height)]
                                    
            for i in range(self.height):
                for j in range(other.width):
                    res = 0
                    for k in range(self.width):
                        res += self.matrix[i][k] * other.matrix[k][j]
                    result[i][j] = res                
            
            return Matrix(result)
        
        else:
            result = [[0] * self.width for j in range(self.height)]
                        
            for i in range(self.height):
                for j in range(self.width):
                    result[i][j] = self.matrix[i][j] * other
            
            return Matrix(result)
    
    
    def __rmul__(self, other):
        return self.__mul__(other)
    
    
    def __getitem__(self, index):
        i, j = self._check(index)        
        return self.matrix[i][j]
    
    
    def __setitem__(self, index, value):
        i, j = self._check(index)
        prev = self.matrix[i][j]
        self.matrix[i][j] = value
        print(f'Element [{i}][{j}] was successfully changed from {prev} to {value}\n{Matrix(self.matrix)}')
   
        
    def _check(self, index):
        i, j = index[0] - 1, index[1] - 1
                
        if not (isinstance(index, tuple) and len(index) == 2):
            raise TypeError('Use A[i, j] to access matrix elements')
        
        if not (0 <= i < self.height or 0 <= j < self.width):
            raise IndexError(f'Matrix has no such element. Its size is {self.height} by {self.width}')

        return i, j
    
    
    def det(self): 
            if self.height != self.width:
                raise ValueError('Matrix must have equal height and width for its determinant to be calculated. Call mathematicians for help.')
            
            n = self.height
            #mas = [list(row) for row in self.matrix]
            mas = [[Fraction(el) for el in row] for row in self.matrix]
            
            row = 0
            for column in range(n):
                if row == n:
                    break
                
                intermediate = None
                for i in range(row, n):
                    if mas[i][column] != 0:
                        intermediate = i
                        break
                if intermediate is None:
                    continue
                
                mas[row], mas[intermediate] = mas[intermediate], mas[row]
                
                for i in range(row + 1, n):
                    factor = mas[i][column] / mas[row][column]
                    for j in range(column, n):
                        mas[i][j] -= factor * mas[row][j]
                row += 1
            
            result = 1
            
            for i in range(n):
                result *= mas[i][i]
            
            if result.denominator == 1:
                return result
            return float(result)
        
    
    def __pow__(self, other):
        if isinstance(other, Matrix):
            raise TypeError('Matrices cannot be raised into the powers of other matrices. Call mathematicians or help.')
        
        if self.height != self.width:
            raise ValueError('Matrix must have equal height and width for them to be raised in any powers. Call mathematicians for help.')
        
        n = other
        result = Matrix(1, self.height)
        base = Matrix(self.matrix)
        
        while n > 0:
            if n & 1:
                result = result * base
            base = base * base
            n >>= 1
        
        return result
            

    def __str__(self):
        
        rows = list()
        for row in self.matrix:
            aligned_row = list()
            for number in row:
                aligned_row.append(str(number).rjust(self.max_len))
            joined_row = ' '.join(aligned_row)
            rows.append(joined_row)
            
        return '\n'.join(rows)
        
        
'''    
def mat_pow(M, n):
    result = [[1, 0], [0, 1]]
    base = M
    
    while n > 0:
        if n & 1:
            result = mat_mult(result, base)
        base = mat_mult(base, base)
        n >>= 1
    return result
'''

matrix1 = [
    [5, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 5, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 5, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 5, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 5, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 5, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 5, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 5, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 5, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 2, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 2, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 2, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 2, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 2, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 2, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 2, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5, 2],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 5],
]
matrix2 = [
    [0.5, -1.0, 1.0, -0.5, 0.5],
    [2.0, -1.5, 0.5, 1.0, -0.5],
    [-1.0, 1.0, 1.0, -1.5, 0.0],
    [-0.5, -2.0, 1.0, 0.0, -2.0],
    [-0.5, -2.5, 2.0, 0.0, 1.5],
]


F = Matrix(1, 3)


#A = Matrix([[1, 2], [3, 4]])
B = Matrix([[7, 8], [10, 11]])
print(B)

#C = Matrix(matrix1)
#D = Matrix(1, 5)
#E = Matrix(0, 5, 10)

#print(B)
#print(C.det())

#print(A ** 2)
#print(A[1, 2])
#A[1, 2] = 100
#print(A)
#print(B)
#print(A * 2)
#print(3 * B)

#print(A + B)

#print(A - B)

#print(A * B)
#print(3 * A)