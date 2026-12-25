'''
Расстояние Левенштейна (редакционное расстояние) — минимальное количество элементарных операций (вставка, удаление или замена одного символа), за которое строку $A$ длины $n$ можно превратить в строку $B$ длины $m$.
'''


def levenshtein(a, b):
    dp = [[0 for _ in range(len(a) + 1)] for _ in range(len(b) + 1)]
    
    for j in range(len(a) + 1):
        dp[0][j] = j
    
    for i in range(len(b) + 1):
        dp[i][0] = i
    
    for i in range(len(b)):
        for j in range(len(a)):
            dp[i][j] = min(
                dp[i][j - 1] + 1,
                dp[i - 1][j] + 1,
                dp[i - 1][j - 1] + int(a[j] != b[i])
            )
            
    for line in dp:
        print(line)
            
    return dp[-1][-1]
        
levenshtein('cat', 'catt')