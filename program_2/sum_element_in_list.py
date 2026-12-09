#Find Sum of Elements in a List Using while loop
arr = [10, 20, 30, 40, 50]
total = 0
i = 0

while i < len(arr):
    total += arr[i]
    i += 1

print(total)