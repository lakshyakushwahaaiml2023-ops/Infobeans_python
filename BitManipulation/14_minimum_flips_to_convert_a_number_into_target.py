# Minimum bit flips to convert a number into target...

def convert1(num, target): #Travserse through the whole number and count different bits
  count = 0
  for i in range(31):
    if ((num >> i) & 1) != ((target >> i) & 1):
      count += 1

  return count

def convert2(num, target): # Use XOR and & gate
  count = 0
  n = num ^ target # Gives set bits where numbers are different
  while n:
    count += 1
    n = n & (n - 1) # Removes the rightmost set bit from n one by one
  
  return count

print(convert1(10, 7))
print(convert2(10, 7))
