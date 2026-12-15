# Move All Zeros to the End of a List using list comprehension
arr = [0, 1, 0, 3, 12]

new = [i for i in arr if i != 0]
new += [0] * arr.count(0)

print(new)