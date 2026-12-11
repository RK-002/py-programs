#Second Largest Number in a List using for loop
arr = [10, 20, 40, 30, 50]

first = second = float('-inf')

for i in arr:
    if i > first:
        second = first
        first = i
    elif i > second and i != first:
        second = i

print(second)