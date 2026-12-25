def merge(A, B):
    a, b = len(A), len(B)
    C = list()
    
    i, j = 0, 0
    while i < a or j < b:
        if i >= a:
            C.append(B[j])
            j += 1
        elif j >= b:
            C.append(A[i])
            i += 1
        elif A[i] < B[j]:
            C.append(A[i])
            i += 1
        else:
            C.append(B[i])
            j += 1
    
    return C


def merge_sort(arr):
    N = len(arr)
    if N == 1:
        return arr
    
    p = N // 2
    left = arr[:p]
    right = arr[p:]
    
    return merge(merge_sort(left), merge_sort(right))

mas = [2, 9, 4, 3, 1, 4, 2, 2, 6, 5]
print(sorted(mas))
print(merge_sort(mas))