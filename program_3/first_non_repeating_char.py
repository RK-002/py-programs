# The First Non-Repeating Character Using list comprehension
s = "programming"

result = [i for i in s if s.count(i) == 1]

if result:
    print(result[0])
else:
    print("No non-repeating character")