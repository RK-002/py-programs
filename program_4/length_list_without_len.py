# Find the Length of a List Without Using len() Using numerate()
arr = [10, 20, 30, 40, 50]

count = 0
for index, value in enumerate(arr):
    count += 1


print(count)