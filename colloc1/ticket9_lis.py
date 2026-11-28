def lis(arr):
    INF = float('INF')
    dp = [INF for _ in range(len(arr) + 1)] 
    dp[0] = -INF
    res = 0
    
    for num in arr:
        idx = -1
        for j in range(len(dp)):
            if dp[j] > num:
                idx = j
                break
        dp[idx] = num
        
        res = max(res, idx)
    
    return res  


def lis_nlogn(arr):  
    INF = float('INF')
    dp = [INF for _ in range(len(arr) + 1)] # dp[i] - минимальное возможное число, на которое оканчивается возр. подпоследовательность длины i
    dp[0] = -INF
    
    pos = [-1 for _ in range(len(arr) + 1)]
    prev = [-1 for _ in range(len(arr))]
    res = 0
    
    for k, num in enumerate(arr):
        l = 0
        r = len(dp) - 1
        idx = r  # Дефолтное значение, если num больше всех, мы запишем его в первый свободный INF
        while l <= r:
            mid = (l + r) // 2
            if dp[mid] >= num:
                idx = mid      # Этот индекс нам подходит (элемент >= num)
                r = mid - 1    # Но мы ищем самый левый (первый) такой элемент
            else:
                l = mid + 1    # Элемент слишком мал, ищем в правой половине
                
        dp[idx] = num
        pos[idx] = k
        prev[k] = pos[idx - 1]
        res = max(res, idx)
        
    ans = list()
    k = pos[res]
    while k != -1:
        ans.append(arr[k])
        k = prev[k]
    
    return (res, ans[::-1])



mas = [3, 1, 4, 1, 5, 9, 2, 6]

print(lis(mas))
print(lis_nlogn(mas))
