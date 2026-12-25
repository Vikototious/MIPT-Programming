def lcs(s1, s2):  # largest common subsequence
    dp = [[0 for _ in range(len(s1) + 1)] for _ in range(len(s2) + 1)]
    
    for i in range(1, len(s2) + 1):
        for j in range(1, len(s1) + 1):
            if s2[i - 1] == s1[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(
                    dp[i][j - 1],
                    dp[i - 1][j]
                )
    
    i, j = len(s2), len(s1)
    res = str()
    
    while i > 0 and j > 0:
        if s2[i - 1] == s1[j - 1]:
            res += s1[j - 1]
            i -= 1
            j -= 1
        elif dp[i][j] == dp[i - 1][j]:
            i -= 1
        else:
            j -= 1
        
    for line in dp: print(line)
    return dp[-1][-1], res[::-1]

print(lcs('abcde', 'acbef'))