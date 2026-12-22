# Find the Intersection of Two Lists Using list comprehension
a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]

result = [i for i in a if i in b]

print(result)