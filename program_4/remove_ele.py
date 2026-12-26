# Remove an Element from a List Using list comprehension
arr = [10, 20, 30, 40, 50]
element = 30

result = [i for i in arr if i != element]

print(result)