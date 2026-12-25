def bubble_sort(arr, key=None, comparator=lambda x, y: x < y):
    n = len(arr)
    
    for i in range(n):
        for j in range(n - i - 1):
            if not key:
                if comparator(arr[j], arr[j + 1]):
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
            else:
                if comparator(key(arr[j]), key(arr[j + 1])):
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                #print('AAAAAAAAAA')
                                    
    return arr


def insertion_sort(mas):
    n = len(mas)
    
    for i in range(1, n):
        temp = mas[i]
        
        j = i - 1       
        while j >= 0 and temp > mas[j]:
            mas[j], mas[j + 1] = mas[j + 1], mas[j]
            j -= 1
        
        mas[j + 1] = temp
    
    return mas


def choice_sort(mas):
    n = len(mas)
    for i in range(n):
        min = float('-inf')
        j_min = None
        for j in range(i, n):
            if mas[j] > min:
                min = mas[j]
                j_min = j
        mas[i], mas[j_min] = mas[j_min], mas[i]
        
    return mas

mas = [1, 4, 3, 2, 0, 10, 100, 200]
#mas = [10000 - i for i in range(10000)]

#mas = ['ab', 'a', 'cba', 'abc', 'ta', 'at', 'bba', 'cca', 'aaaaa']

#print(bubble_sort(mas, key=lambda x: len(x), comparator=lambda x, y: x > y))

print(bubble_sort(mas))
print(insertion_sort(mas))
print(choice_sort(mas))