# Sum of digits in a number Using for loop and string
n = 1234
total = 0

for i in str(n):
    total += int(i)

print(total)