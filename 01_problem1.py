'''Write a program to read the text from a given file ‘poems.txt’ and find out whether it
contains the word ‘twinkle’'''


with open ("poem.txt") as f:
    content = f.read()

if("Twinkel" in content):
    print(f"The word twinkel present in this file")
else:
    print(f"This word is not present in this file ")        