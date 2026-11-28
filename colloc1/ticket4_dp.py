def jump(arr):
    if not arr: return False
    if len(arr) == 1: return arr[0]
    dp = [0] * len(arr)  # dp[i] - стоимость попадания в точку i
    dp[0] = price[0]
    dp[1] = dp[0] + price[1]

    for i in range(2, len(dp)):
        dp[i] = min(dp[i - 1], dp[i - 2]) + price[i]
    
    return dp[-1]


def jump_path(arr):
    if not arr: return False
    if len(arr) == 1: return arr[0]
    dp = [0] * len(arr)  # dp[i] - стоимость попадания в точку i
    prev = [-1] * len(arr)  # prev[i] - индекс элемента, из которого мы попали в i
    dp[0] = price[0]
    dp[1] = dp[0] + price[1]
    
    prev[1] = 0
    

    for i in range(2, len(dp)):
        if dp[i - 1] < dp[i - 2]:
            dp[i] = dp[i - 1] + price[i]
            prev[i] = i - 1
        else:
            dp[i] = dp[i - 2] + price[i]
            prev[i] = i - 2
    
    path = list()
    prices = list()
    cur = len(arr) - 1
    while cur != 0:
        path.append(cur)
        prices.append(price[cur])
        cur = prev[cur]
    prices.append(price[0])
        
    return (dp[-1], (path + [0])[::-1], prices[::-1], sum(prices))



price = [1, 2, 4, 9, 1, 15, 2, 4, 6, 10] 
print(jump_path(price))

