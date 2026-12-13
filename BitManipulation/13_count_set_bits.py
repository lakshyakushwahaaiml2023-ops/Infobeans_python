# Count the number of set bits...

def countSetBits(num):
  count = 0
  for i in range(31):
    if (num >> i) % 2 == 1: count += 1

  return count

print(countSetBits(15))
