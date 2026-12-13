#write apython function to print multiplication table of given number 
def multitable(n):
    for i in range(1,11):
        print(f"{n}x{i} =  {n*i}")
multitable(5)