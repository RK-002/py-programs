# the Second Smallest Number in a List Using for loop
arr = [10, 5, 20, 8, 15]

first = second = float('inf')

for i in arr:
    if i < first:
        second = first
        first = i
    elif i < second and i != first:
        second = i

print(second)