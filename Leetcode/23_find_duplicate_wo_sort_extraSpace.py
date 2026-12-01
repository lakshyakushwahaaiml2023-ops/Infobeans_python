nums = [1,4,2,5,5,3,6]

slow = nums[0]
fast = nums[0]

while True:

    slow = nums[slow]
    fast = nums[nums[fast]]

    if fast == slow:
        break

slow = nums[0]

while slow != fast:
    slow = nums[slow]
    fast = nums[fast]

print(f"Duplicate element: {slow}")