# Subsets

def subsets(arr):
  ans = []
  n = len(arr)
  m = 1 << n

  for i in range(m):
    curr = []
    for j in range(n):
      if (i >> j) % 2 == 1: curr.append(arr[j])
    ans.append(curr)
    # print(ans)
  return ans

arr = [1,2,3]
print(subsets(arr))
