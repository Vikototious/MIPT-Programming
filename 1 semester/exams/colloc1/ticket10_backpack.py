def backpack(weights, values, W):
    dp = [[0 for _ in range(W + 1)] for _ in range(len(weights) + 1)]  # dp[i][k] - макс суммарная стоимость первых i предметов суммарным весов не больше k 
    
    for i in range(1, len(weights) + 1):
        for j in range(W + 1):
            dp[i][j] = dp[i - 1][j]
            if j - weights[i - 1] >= 0:
                dp[i][j] = max(dp[i][j], dp[i - 1][j - weights[i - 1]] + values[i - 1])
                
    cur_weight = W
    items = list()
    
    for i in range(len(weights), 0, -1):
        if dp[i][cur_weight] == dp[i - 1][cur_weight]:
            continue
        items.append(i - 1)
        cur_weight -= weights[i - 1]
    
    for line in dp: print(line)
    return (dp[-1][-1], items[::-1])

weights = [4, 7, 5, 3, 9, 12, 8, 6, 4, 7, 10, 15, 3, 5, 6, 8, 11, 2, 9, 14]
values = [12, 22, 11, 6, 25, 30, 20, 15, 10, 24, 28, 40, 9, 13, 18, 17, 31, 5, 22, 38]
W = 50

print(backpack(weights, values, W))