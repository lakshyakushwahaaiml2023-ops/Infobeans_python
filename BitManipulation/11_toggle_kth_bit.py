# Toggle the kth bit

def toggle(num, k):
  return num ^ (1 << k)

print(toggle(15, 3))
