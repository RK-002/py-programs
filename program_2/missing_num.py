# Missing Number in a List Using set()
arr = [1, 2, 3, 5]

all_numbers = set(range(1, 6))
missing = all_numbers - set(arr)

print(missing.pop())