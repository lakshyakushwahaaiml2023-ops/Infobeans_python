def climb(cost):

  dp = [-1 for _ in range(len(cost))]

  def jump(index):
    if index >= len(cost): return 0
    if dp[index] != -1: return dp[index]
    dp[index] = cost[index] + min(jump(index + 1), jump(index + 2))
    return dp[index]

  return min(jump(0), jump(1))

cost = [1,2,1,2,4,1,2,1,1,100,120]
print(climb(cost))
