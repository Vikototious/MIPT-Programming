import random

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[random.randint(0, len(arr) - 1)]
    
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quicksort(left) + middle + quicksort(right)

mas = [2, 9, 4, 3, 1, 4, 2, 2, 6, 5]
print(sorted(mas))
print(quicksort(mas))