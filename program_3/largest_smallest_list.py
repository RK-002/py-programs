# Find the Largest and Smallest Number in a List Using for loop
arr = [15, 5, 30, 10, 25]

largest = arr[0]
smallest = arr[0]

for i in arr:
    if i > largest:
        largest = i

    if i < smallest:
        smallest = i

print("Largest:", largest)
print("Smallest:", smallest)