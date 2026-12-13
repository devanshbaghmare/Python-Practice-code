running = True
while running:
    try:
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
    except ValueError:
        print("Error: Please enter valid number !")