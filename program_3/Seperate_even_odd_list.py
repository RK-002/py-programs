# Separate Even and Odd Numbers in a List Using filter()
arr = [1, 2, 3, 4, 5, 6]

even = list(filter(lambda x: x % 2 == 0, arr))
odd = list(filter(lambda x: x % 2 != 0, arr))

print("Even:", even)
print("Odd:", odd)