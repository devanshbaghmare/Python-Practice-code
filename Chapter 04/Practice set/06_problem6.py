#create an empty dictionary. allow 4 friends to 
#enter their favorite language as value and use key
#as their names.assume that he names are unique

s ={}

name = input("enter friends name :")
lang = input("enter language name : ")
s.update({name:lang})

name = input("enter friends name :")
lang = input("enter language name : ")
s.update({name:lang})

name = input("enter friends name :")
lang = input("enter language name : ")
s.update({name:lang})

name = input("enter friends name :")
lang = input("enter language name : ")
s.update({name:lang})

print(s)