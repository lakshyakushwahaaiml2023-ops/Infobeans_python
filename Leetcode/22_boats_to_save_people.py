people = [3, 2, 2, 1, 4, 6]
limit = 5
min_boats = len(people)

people.sort()
left = 0
right = len(people) - 1
count = 1

while left < right:
    if people[left] + people[right] <= limit:
        print(f"Boat {count}: {people[left]} | {people[right]}")
        count += 1
        min_boats -= 1
        left += 1
        right -= 1

    else:
        print(f"Boat {count}: {people[right]}")
        count += 1
        right -= 1
print(f"Boat {count}: {people[right]}")


print(f"Minimum boats: {min_boats}")