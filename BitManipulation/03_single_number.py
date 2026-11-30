nums = [1, 2, 3, 2, 1, 3, 4]
ans = 0
for i in nums:
    ans ^= i
print(ans)