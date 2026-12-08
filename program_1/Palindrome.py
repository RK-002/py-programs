# Palindrome check using reverse
s = "madam"

rev = "".join(reversed(s))

if s == rev:
    print("Palindrome")
else:
    print("Not Palindrome")