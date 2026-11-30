def check_kth(num, k):
    return (num << k) & 1

print(f"5th bit of 85 is set: {check_kth(85, 5)}")
print(f"0th bit of 85 is set: {check_kth(85, 0)}")
print(f"4th bit of 85 is set: {check_kth(85, 4)}")
