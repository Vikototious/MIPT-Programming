def bin_search(arr, x):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == x:
            return mid
        if arr[mid] > x:
            right = mid - 1
        else:
            left = mid + 1
    
    print(left, right)
    
    return False

mas = [1, 2, 4, 5, 7, 14, 20, 21, 22, 23, 30, 31] # массив всегда упорядоченный

print(bin_search(mas, 21))
print(bin_search(mas, 10))