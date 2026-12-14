# Armstrong Number Using sum() and generator
n = 153

total = sum(int(i) ** 3 for i in str(n))

if total == n:
    print("Armstrong")
else:
    print("Not Armstrong")