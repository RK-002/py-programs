# All Pairs Whose Sum Equals a Target Using set
arr = [2, 4, 3, 5, 7, 8]
target = 10
seen = set()

for i in arr:
    diff = target - i

    if diff in seen:
        print(diff, i)

    seen.add(i)