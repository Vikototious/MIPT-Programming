import random

def quickselect(arr, k):
    l, r = 0, len(arr) - 1
    while True:
        if l == r:
            return arr[l]
                    
        lt, i, gt = l, l, r
        p = arr[random.randint(l, r)]
        while i <= gt:            
            if arr[i] < p:
                arr[i], arr[lt] = arr[lt], arr[i]
                i += 1
                lt += 1
            elif arr[i] > p:
                arr[i], arr[gt] = arr[gt], arr[i]
                gt -= 1 
            else:
                i += 1
            
        if k < lt:
            r = lt - 1
        elif k > gt:
            l = gt + 1
        else:
            return p
    
mas = [2, 9, 4, 3, 1, 4, 2, 2, 6, 5]
print(sorted(mas))
print(quickselect(mas, 5))