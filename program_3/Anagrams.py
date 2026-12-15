# Check Whether Two Strings Are Anagrams Using count()
a = "listen"
b = "silent"

if len(a) == len(b):
    result = True

    for i in a:
        if a.count(i) != b.count(i):
            result = False
            break
else:
    result = False

if result:
    print("Anagram")
else:
    print("Not Anagram")