def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def insertion_sort(arr):
    for i in range(1, len(arr)):
        j = i - 1
        cur = arr[i]
        while j >= 0 and arr[j] > cur:
            arr[j + 1], arr[j] = arr[j], arr[j + 1]
            j -= 1
        arr[j + 1] = cur
        
    return arr

def choice_sort(arr):
    for i in range(len(arr) - 1):
        m = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[m]:
                m = j
        arr[i], arr[m] = arr[m], arr[i]
        
    return arr


mas = [43, 43, 46, 23, 18, 37, 13, 25, 35, 37, 15, 24, 44, 18, 16, 8, 41, 18, 8, 28]
print(bubble_sort(mas))
print(insertion_sort(mas))
print(choice_sort(mas))