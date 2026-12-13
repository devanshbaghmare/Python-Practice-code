def Multiplication_Table():
    print("== MULTIPLICATION TABLE ==")           
    while(1):

        num = int(input("enter number :"))
        n = int(input("enter number for range of table :"))
        if n<=0:
            print("please enter valid range !!")

        else:
            for i in range(1,n+1):
                print(f"{num} x {i} = {i*num}")
        while(1):
            dec = input("Do you wanna repeat (yes/no):")
            dec = dec.strip().lower()
            if dec == "yes":
                print("repeat the process again :")
                break
            elif dec == "no":
                print("thanks for your response")
                break
            else:
                print("invalid response please enter yes or no ")
        if dec == "no":
            break

def Factorial():

    print("== FACTORIAL ==")
    while(1):
            while(1):


                    
                n = int(input("Enter a number :"))
                result = 1
                if n<0:
                    print("invalid input!! try again")

                else:
                            
                    for i in range(1,n+1):
                        result = result*i
                    print(f" factorial of {n} is : {result}")
                    break
            while(1):
                response = input("do you wanna use again (yes or no) :")
                response = response.strip().lower()
                if response == "yes":
                    print("repeat the process :")
                    break
                elif response == "no":
                    print("thanks for response !") 
                    break

                else:
                    print("invalid input please enter yes or no :")

            if response == "no":
                break     

def Square():
    while(1):
        print("== SQUARE ==")
        num = int(input("Enter a number :"))
        sqr = num * num 
        print(f"Square of number is : {sqr}")
        while(1):
            dec = input("Do you wanna do again ( yes or no ) :")
            dec = dec.strip().lower()
            if dec =="yes":
                print("repeat the process")
                break

            elif dec == "no":
                print("Thanks for your response !")
                break
            else:
                print("invalid response please enter yes or no .")
        if dec =="no":             
            break 


def smart_Calculator():
    running = True
    while running:
     
            num1 = float(input("Enter number :"))
            num2 = float(input("Enter number :"))

            op = input("enter operator(+,-,*,/) : ")

            if op =='+':
                print(f"sum of {num1} + {num2} is : {num1 + num2}")
            elif op =='-':
                print(f"subtraction of {num1} - {num2} is : {num1 - num2}")
            elif op =='*':
                print(f"multiplication of {num1} x {num2} is : {num1 * num2}")
            elif op =='/':
                if num2 == 0:
                    print("you Do not divid your number by zero")
                else:
                    print(f"division of {num1} / {num2} is : {num1 / num2}")

            else:
                print(" !! invlaid Operator please  Enter operator Again !!")
            response = input("Calculate Again(yes/NO) : ")
            res = response.lower()
            if res == "yes":
                continue
            else:
                break

try:
    while(1):
        print("choose any a number betweeen 1 to 5:")
        print("1.Multiplication table  ")
        print("2.factorial of a number ")
        print("3.square of a number ")
        print("4.smart calculator ")
        print("5.exit")

        choose = int(input(" Choose mathtool as you wish:"))

        if choose == 5:
            print("thanks for response !")
            break

        elif choose == 1:
            Multiplication_Table()
        elif choose == 2:
            Factorial()
        elif choose == 3:
            Square()
        elif choose == 4:
            smart_Calculator()

except ValueError:

    print("please enter valid number")

        