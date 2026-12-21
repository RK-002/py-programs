# Left Rotate an Array by N Positions Using a loop
arr = [1, 2, 3, 4, 5]
n = 2

for i in range(n):
    x = arr.pop(0)
    arr.append(x)

print(arr)