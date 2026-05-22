'''A file contains a word “Donkey” multiple times. You need to write a program which
replaces this word with ##### by updating the same file'''



word = "Donkey"


with open("file.txt") as f:
    content = f.read()
    Newcontent = "######"

if (word in content):
   a = content.replace(word, Newcontent)

with open("file.txt","w") as f:
    f.write(a)

    

