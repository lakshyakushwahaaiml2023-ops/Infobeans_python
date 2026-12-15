def climb(cost):
    n = len(cost)
    if n == 1: return 0
    if n == 2: return min(cost[0], cost[1])

    dp = [-1] * n
    dp[0] = cost[0]
    dp[1] = cost[1]

    for i in range(2, n):
        dp[i] = min(cost[i] + dp[i-1], cost[i] + dp[i-2])

    return min(dp[-1], dp[-2])

cost = [10, 15, 30]
#dp = [1, 100, 2, 3, 3, 103, 4,5, 104, 6 ]
print(climb(cost))
