# the missing number in an array Using a set
arr = [1, 2, 4, 5]
n = 5

numbers = set(arr)

for i in range(1, n + 1):
    if i not in numbers:
        print(i)