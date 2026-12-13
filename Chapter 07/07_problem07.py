''' 
for n = 3
  *
 ***
*****

'''
n = int(input("enter number :"))
for i in range (n):
    for j in range(n-i-1):
        print(" ",end="")
    for k in range(2*i+1):
        print("*",end="")
    print()
        

    