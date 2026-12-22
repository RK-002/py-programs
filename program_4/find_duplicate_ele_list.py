# Find the Duplicate Elements in a List Using a dictionary
arr = [1, 2, 3, 2, 4, 5, 1]

frequency = {}

for i in arr:
    frequency[i] = frequency.get(i, 0) + 1

for key, value in frequency.items():
    if value > 1:
        print(key)