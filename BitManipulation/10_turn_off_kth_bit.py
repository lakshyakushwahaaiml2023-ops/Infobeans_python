# Turn off the kth bit

def turnOff(num, k):
  return num & ~(1 << k)

print(turnOff(10, 3))
