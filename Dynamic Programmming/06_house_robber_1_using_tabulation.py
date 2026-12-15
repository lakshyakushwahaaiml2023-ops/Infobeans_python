money = [6, 10, 1, 2, 15]

def rob(money):
    
    if len(money) == 1: return money[0]
    dp = [-1] * len(money)
    dp[0] = money[0]
    dp[1] = max(money[0], money[1])
    for i in range(2, len(money)):
        dp[i] = max(money[i] + dp[i-2], dp[i-1])
        print(dp)

    return dp[-1]

print(rob(money))
