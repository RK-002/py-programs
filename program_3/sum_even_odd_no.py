# the Difference Between Sum of Even and Odd Numbers Using for loop
arr = [1, 2, 3, 4, 5, 6]

even = 0
odd = 0

for i in arr:
    if i % 2 == 0:
        even += i
    else:
        odd += i

print(even - odd)