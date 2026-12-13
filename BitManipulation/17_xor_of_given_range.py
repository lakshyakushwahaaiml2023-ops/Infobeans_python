# XOR of numbers in range...

def xor_range(left, right):
  
  def xor_upto(num):
    if num % 4 == 0: return num
    if num % 4 == 1: return 1
    if num % 4 == 2: return num + 1
    return 0

  return xor_upto(left - 1) ^  xor_upto(right)

print(xor_range(3, 5))
print(xor_range(4, 8))
