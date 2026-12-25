# Insert an Element at a Given Position Using slicing
arr = [10, 20, 30, 40]

element = 25
position = 2

result = arr[:position] + [element] + arr[position:]

print(result)