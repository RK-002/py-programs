# The First Non-Repeating Character Using count()
s = "programming"

for i in s:
    if s.count(i) == 1:
        print(i)
        break