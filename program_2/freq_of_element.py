#Frequency of Each Element in a List Using count()
arr = [1, 2, 2, 3, 3, 3]

for i in set(arr):
    print(i, "=", arr.count(i))