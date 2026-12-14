def fibo(num):
  if num == 0 or num == 1: return num
  return fibo(num - 1) + fibo(num - 2)

seen = {
  0: 0,
  1: 1
}
def fibo_dp(num):
  if num in seen: return seen[num]
  seen[num] = fibo_dp(num - 1) + fibo_dp(num - 2)
  return seen[num]

print(fibo(10))
print(fibo_dp(10))
