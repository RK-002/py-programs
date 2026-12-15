# the Difference Between Sum of Even and Odd Numbers Using filter()
arr = [1, 2, 3, 4, 5, 6]

even = sum(filter(lambda x: x % 2 == 0, arr))
odd = sum(filter(lambda x: x % 2 != 0, arr))

print(even - odd)