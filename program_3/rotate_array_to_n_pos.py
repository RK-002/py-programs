# Rotate an Array to the Right by N Positions Using pop() and insert()
arr = [1, 2, 3, 4, 5]
n = 2

for i in range(n):
    x = arr.pop()
    arr.insert(0, x)

print(arr)