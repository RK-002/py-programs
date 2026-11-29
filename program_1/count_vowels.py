#count the number of vowels in a sentence
s = "Hello World"
count = 0

    for i in "aeiou":
    count += s.lower().count(i)

    print("Number of vowels:", count)