def rob(self, nums):
  # dp = [-1 for _ in range(len(nums))]

  def loot(nums):
    dp = [-1 for _ in range(len(nums))]
    def solve(index):
      if index >= len(nums): return 0
      if dp[index] != -1: return dp[index]
      pick = nums[index] + solve(index + 2)
      skip = solve(index + 1)
      dp[index] = max(pick, skip)
      return dp[index]

    return solve(0)

  if len(nums) == 1: return nums[0]
  return max(loot(nums[:-1]), loot(nums[1:]))
