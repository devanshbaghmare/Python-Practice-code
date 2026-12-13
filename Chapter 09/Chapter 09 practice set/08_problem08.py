#  Write a program to make a copy of a text file “poems.txt”.
with open("poems.txt") as f:
    copy = f.read()

with open("copypoem.txt","w") as f:
    f.write(copy)

