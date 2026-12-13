# Single Number III

def singleNumber(arr):

  xor = 0
  for i in arr: xor ^= i

  mask = (xor & (xor - 1)) ^ xor

  a = 0
  b = 0

  for i in arr:
    if i & mask: a ^= i
    else: b ^= i

  return [a, b]

arr = [1, 2, 1, 3, 2, 5]
print(singleNumber(arr))
