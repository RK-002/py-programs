# Difference Between Two Lists Using a for loop
a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]

result = []

for i in a:
    if i not in b:
        result.append(i)

print(result)