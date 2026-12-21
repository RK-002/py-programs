# Left Rotate an Array by N Positions Using slicing
arr = [1, 2, 3, 4, 5]
n = 2

result = arr[n:] + arr[:n]

print(result)