# Insert an Element at a Given Position Using a loop
arr = [10, 20, 30, 40]

element = 25
position = 2

result = []

for i in range(len(arr) + 1):
    if i == position:
        result.append(element)

    if i < len(arr):
        result.append(arr[i])

print(result)