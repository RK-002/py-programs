# Find the smallest number in a list using if-else
arr = [25, 10, 45, 5, 30]
small = arr[0]

for i in arr:
    if i < small:
        small = i

print(small)