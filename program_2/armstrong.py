# Armstrong Number Using for loop and string
n = 153
total = 0

for i in str(n):
    total += int(i) ** 3

if total == n:
    print("Armstrong")
else:
    print("Not Armstrong")