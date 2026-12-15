# Separate Even and Odd Numbers in a List Using list comprehension
arr = [1, 2, 3, 4, 5, 6]

even = [i for i in arr if i % 2 == 0]
odd = [i for i in arr if i % 2 != 0]

print("Even:", even)
print("Odd:", odd)