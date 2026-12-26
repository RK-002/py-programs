# Difference Between Two Lists Using set difference
a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]

result = list(set(a) - set(b))

print(result)