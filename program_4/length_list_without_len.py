# Find the Length of a List Without Using len() Using a while loop
arr = [10, 20, 30, 40, 50]

count = 0
i = 0

while i < len(arr):
    count += 1
    i += 1

print(count)