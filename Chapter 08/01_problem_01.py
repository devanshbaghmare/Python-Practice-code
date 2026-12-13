#write a program using functions to find greatest of three numbers
def greater(a,b,c):
    if a>b and a>c:
        return a
    elif b>c:
        return b
    else:
        return c

a = 10
b = 18
c = 111
print("the greater number is :",greater(a,b,c))
