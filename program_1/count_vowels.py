#count the number of vowels in a sentence
sen=input("Enter a sentence: ")
count=0
for ch in sen:
    if ch.lower() in "aeiou":
        count=count+1
print (count)