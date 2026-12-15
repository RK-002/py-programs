# Check Whether Two Strings Are Anagrams Using dictionary
a = "listen"
b = "silent"

freq1 = {}
freq2 = {}

for i in a:
    freq1[i] = freq1.get(i, 0) + 1

for i in b:
    freq2[i] = freq2.get(i, 0) + 1

if freq1 == freq2:
    print("Anagram")
else:
    print("Not Anagram")