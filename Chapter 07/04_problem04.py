#write a program to find whether given number is prime or not
num = int(input("enter number :"))
is_prime = True
if num >1:
    for i in range (2,num):
        if num %i == 0:
            is_prime = False
            break
          

else:
    is_prime= False
if is_prime:
    print(f"The number {num} is Prime number")
else:
    print(f"The number {num} is not Prime number")