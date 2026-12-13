# Power of Two

def isPower(num):
  return num & (num - 1) == 0


print(isPower(2))
print(isPower(20))
print(isPower(128))
