def fib_memo(n, memory = dict()):
    if n == 1:
        return 1
    if n == 2:
        return 1
    if n not in memory:
        memory[n] = fib_memo(n - 1, memory) + fib_memo(n - 2, memory)
    return memory[n]


print(fib_memo(10000))