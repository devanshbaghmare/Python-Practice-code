#write a program to find a factorial of given number using for loop
n = int(input("enter Numer :"))
fact = 1
for i in range(1,n+1):
    fact*=i
print(f"Factorial of {n} is : {fact}")

