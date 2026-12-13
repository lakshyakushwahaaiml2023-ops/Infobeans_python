# Score After Flipping Matrix...
# You can flip any row or collumn of the binary matrix...
# Maximize the score of the matrix...

def maximizeScore(grid):
  
  col_len = len(grid[0])
  score = 0

  # First -> Make sure that first column of every row contains 1's
  for row in grid:
    if row[0] == 0:
      for col in range(col_len): row[col] ^= 1


  # Second -> In every column make sure the number of ones are more than number of zeroes
  for col in range(col_len):
    zeros, ones = 0, 0
    for row in grid:
      if row[col] == 0: zeros += 1
      else: ones += 1

    if zeros > ones:
      for row in grid: row[col] ^= 1

  #Third -> Now calculatethe final score...
  pow = 2 ** (col_len - 1)
  for col in range(col_len):
      for row in grid:
        score += row[col] * pow
      pow = pow // 2

  return score

grid = [
  [0, 0, 1, 1],
  [1, 0, 1, 0],
  [1, 1, 0, 0]
]

print(maximizeScore(grid))
