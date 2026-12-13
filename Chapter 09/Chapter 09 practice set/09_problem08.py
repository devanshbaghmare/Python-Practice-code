#9. Write a program to find out whether a file is identical and matches the content of another

with open("poems.txt") as f:
    content1 = f.read()

with open("copypoem.txt") as f:
    content2 = f.read()

if content1 == content2:
    print("true")

else:
    print("false")