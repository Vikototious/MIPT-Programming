def levenstein(s1, s2):
    dp = [[0 for _ in range(len(s2) + 1)] for _ in range(len(s1) + 1)]  # dp[i][j] - минимальное число операций, превращающее строку s1[:i] в строку s2[:j]
    
    for i in range(len(s1) + 1):
        dp[i][0] = i
    for j in range(len(s2) + 1):
        dp[0][j] = j
    for i in range(1, len(s1) + 1):
        for j in range(1, len(s2) + 1):
            dp[i][j] = min(
                dp[i - 1][j] + 1,  # удаление т.к. длина i меньше
                dp[i][j - 1] + 1,  # вставка т.к. длина i ，больше
                dp[i - 1][j - 1] + int(s1[i - 1] != s2[j - 1])                
            )
     
    for line in dp: print(line)
    
    return dp[-1][-1]
    
    
print(levenstein('abcd', 'abcdefgh'))