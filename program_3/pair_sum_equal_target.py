# All Pairs Whose Sum Equals a Target Using dictionary
arr = [2, 4, 3, 5, 7, 8]
target = 10
seen = {}

for i in arr:
    diff = target - i

    if diff in seen:
        print(diff, i)

    seen[i] = True