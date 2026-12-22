# Find the Duplicate Elements in a List Using count()
arr = [1, 2, 3, 2, 4, 5, 1]

for i in arr:
    if arr.count(i) > 1:
        if arr.index(i) == arr.index(i):
            print(i)
            arr = arr.copy()
            arr.remove(i)