def mat_mult(A, B):
    C = [[0, 0], [0, 0]]
    
    for i in range(2):
        for j in range(2):
            res = 0
            for k in range(2):
                res += A[i][k] * B[k][j]
            C[i][j] = res
    
    return C


def mat_pow(M, n):
    result = [[1, 0], [0, 1]]
    base = M
    
    while n > 0:
        if n & 1:
            result = mat_mult(result, base)
        base = mat_mult(base, base)
        n >>= 1
    return result

def fib(n):
    M = [[1, 1], [1, 0]]
    return mat_pow(M, n)[0][1]

print(fib(100))



def fib_memo(n, memory = {}):
    if n == 1:
        return 1
    if n == 2:
        return 1
    
    if n not in memory:
        memory[n] = fib_memo(n - 1) + fib_memo(n - 2)
    return memory[n]

print(fib_memo(100))
    