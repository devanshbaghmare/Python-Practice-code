#A file contains a word "Donkey" multiple times. you
#need to write a program which replaces this word with ####
# by updating the same file.
words = "donkey"
with open("file.txt","r") as f:
    content = f.read()

newcontent = content.replace(words,"#"*len(words))
with open("file.txt","w") as f:
    f.write(newcontent)