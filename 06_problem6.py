'''Write a program to find out whether a file is identical and matches the content of another
file.'''


with open("poem.txt") as f:
    content1 = f.read()

with open("copy_file.txt",) as f:
    content2 = f.read()

if content1 in content2:
    print("Yes this is identical ")
else:
    print("No this is not identical")        