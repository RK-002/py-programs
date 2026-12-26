# Remove an Element from a List Using a loop
arr = [10, 20, 30, 40, 50]
element = 30

result = []

for i in arr:
    if i != element:
        result.append(i)

print(result)