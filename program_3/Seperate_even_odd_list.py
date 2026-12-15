# Separate Even and Odd Numbers in a List Using for loop
arr = [1, 2, 3, 4, 5, 6]

even = []
odd = []

for i in arr:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Even:", even)
print("Odd:", odd)