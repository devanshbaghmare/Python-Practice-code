#write a program to find the gratest of four numbers entered by the user.
a = int(input("enter a number : "))
b = int(input("enter a number : "))
c = int(input("enter a number : "))
d = int(input("enter a number : "))

if(a>b and a>c and a>d):
    print(f"the greatest number is {a}")
elif(b>c and b>d):
    print(f"the greatest number is {b}")
elif(c>d):
    print(f"the greatest number is {c}")
else:
    print(f"the greatest number is {d}")

    #direct mwthod is 
print("the greater number is ",max(a,b,c,d))