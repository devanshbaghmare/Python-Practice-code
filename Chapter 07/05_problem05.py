#write program to find the sum of first n natural numbers using while loop 
n = int(input("enter number :"))
sum = 0
for i in range(1,n+1):
    sum+=i
    i+=1
print(f"the sum of first {n} mubers is : {sum}")