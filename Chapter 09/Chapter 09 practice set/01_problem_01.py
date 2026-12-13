#write a program to read the text from a given file 'poems.txt' and find out whether it contains the word 'twinkle'
f = open("poems.txt")
data =f.read()
if 'twinkle' in data:
    print("twinkle is present in poem")
else:    
    print("twinkle is not present in poem")
f.close()