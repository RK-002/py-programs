# Missing Number in a List Using for loop
arr = [1, 2, 3, 5]

for i in range(1, 6):
    if i not in arr:
        print(i)