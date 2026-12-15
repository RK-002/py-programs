# Move All Zeros to the End of a List using for loop
arr = [0, 1, 0, 3, 12]

new = []

for i in arr:
    if i != 0:
        new.append(i)

zeros = len(arr) - len(new)

for i in range(zeros):
    new.append(0)

print(new)