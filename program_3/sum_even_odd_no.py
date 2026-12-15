# the Difference Between Sum of Even and Odd Numbers Using list comprehension and sum()
arr = [1, 2, 3, 4, 5, 6]

even = sum([i for i in arr if i % 2 == 0])
odd = sum([i for i in arr if i % 2 != 0])

print(even - odd)