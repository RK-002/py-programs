#Second Largest Number in a List using max() and remove()
arr = [10, 20, 40, 30, 50]

largest = max(arr)
arr.remove(largest)

second = max(arr)

print(second)