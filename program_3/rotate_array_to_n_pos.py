# Rotate an Array to the Right by N Positions Using reverse()
arr = [1, 2, 3, 4, 5]
n = 2

n = n % len(arr)

arr.reverse()
arr[:n] = reversed(arr[:n])
arr[n:] = reversed(arr[n:])

print(arr)