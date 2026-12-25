import random

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    
    #pivot = arr[len(arr) // 2]  # determinate choice, may work longer
    pivot = random.choice(arr)  # random choice, works fast anyways
    
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quicksort(left) + middle + quicksort(right)


mas = [random.randint(1, 10000) for _ in range(1000)]
print(mas)
print(quicksort(mas))