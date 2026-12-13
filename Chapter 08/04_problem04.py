#write a recursive function to calculate the sum of first n natural numbers

def sum_natural_n(n):
   
   if n == 0 :
    return 0
   return n + sum_natural_n(n-1)


n = 4
print(sum_natural_n(n))