# Left Rotate an Array by N Positions Using reverse operations
arr = [1, 2, 3, 4, 5]
n = 2

n = n % len(arr)

arr[:n] = reversed(arr[:n])
arr[n:] = reversed(arr[n:])
arr.reverse()

print(arr)