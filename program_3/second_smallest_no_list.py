# the Second Smallest Number in a List Using min() and remove()
arr = [10, 5, 20, 8, 15]

smallest = min(arr)
arr.remove(smallest)

second = min(arr)

print(second)