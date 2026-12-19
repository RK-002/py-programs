# Find the Difference Between Maximum and Minimum Using for loop
arr = [10, 25, 5, 40, 15]

largest = arr[0]
smallest = arr[0]

for i in arr:
    if i > largest:
        largest = i

    if i < smallest:
        smallest = i

print(largest - smallest)