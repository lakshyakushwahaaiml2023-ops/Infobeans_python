# Turn on the kth bit

def turnOn(num, k):
  return num | (1 << k)

print(turnOn(0, 3))
