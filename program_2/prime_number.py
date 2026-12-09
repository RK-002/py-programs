# Check Prime Number Using while loop
n = 7
i = 1
count = 0

while i <= n:
    if n % i == 0:
        count += 1
    i += 1

if count == 2:
    print("Prime")
else:
    print("Not Prime")