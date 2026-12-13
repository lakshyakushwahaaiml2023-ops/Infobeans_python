# Set the first unset bit

def setBit(num):
  return num | (num + 1)

print(setBit(15))
